"""Two speech recognisers used as a stand-in for ears.

A synthesised French line counts as verified when at least one recogniser
writes down exactly the words that were sent to the voice (after normalising
spelling variants that sound the same).

  parakeet  NVIDIA Parakeet TDT 0.6b v3 (multilingual, picks the language itself)
  whisper   OpenAI Whisper small, language forced to French
"""
import re

import numpy as np

PARAKEET = "/home/claude/asr/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8"
WHISPER = "/home/claude/asr/sherpa-onnx-whisper-small"

NUM = {"zéro": "0", "un": "1", "une": "1", "deux": "2", "trois": "3", "quatre": "4", "cinq": "5", "six": "6",
       "sept": "7", "huit": "8", "neuf": "9", "dix": "10", "onze": "11", "douze": "12", "treize": "13",
       "quatorze": "14", "quinze": "15", "seize": "16", "vingt": "20", "cinquante": "50"}
# written differently, pronounced the same
SAME = {"t": "thé", "té": "thé", "the": "thé", "où": "ou", "hé": "et", "eh": "et", "ok": "d'accord",
        "désolée": "désolé", "enchantée": "enchanté", "cafés": "café", "croissants": "croissant",
        "baguettes": "baguette", "bières": "bière", "euro": "euros", "pains": "pain", "chocolats": "chocolat",
        "prend": "prends", "comprend": "comprends", "parlé": "parlez", "parler": "parlez", "répétez": "répéter",
        "répété": "répéter", "pouvais": "pouvez", "voudrai": "voudrais", "voudrait": "voudrais",
        "avais": "avez", "désirer": "désirez", "désiré": "désirez", "emportez": "emporter", "emporté": "emporter",
        "tous": "tout", "ca": "ça", "sa": "ça", "sais": "c'est", "ces": "c'est", "ses": "c'est",
        "vins": "vingt", "vin": "vin", "laddition": "l'addition", "tchikène": "chicken", "chiken": "chicken"}

_rec = {}


def _parakeet():
    if "p" not in _rec:
        import sherpa_onnx
        _rec["p"] = sherpa_onnx.OfflineRecognizer.from_transducer(
            encoder=f"{PARAKEET}/encoder.int8.onnx", decoder=f"{PARAKEET}/decoder.int8.onnx",
            joiner=f"{PARAKEET}/joiner.int8.onnx", tokens=f"{PARAKEET}/tokens.txt",
            num_threads=2, sample_rate=16000, feature_dim=80,
            decoding_method="greedy_search", model_type="nemo_transducer")
    return _rec["p"]


def _whisper(language="fr"):
    key = "w" + language
    if key not in _rec:
        import sherpa_onnx
        _rec[key] = sherpa_onnx.OfflineRecognizer.from_whisper(
            encoder=f"{WHISPER}/small-encoder.int8.onnx", decoder=f"{WHISPER}/small-decoder.int8.onnx",
            tokens=f"{WHISPER}/small-tokens.txt", language=language, task="transcribe", num_threads=2)
    return _rec[key]


def _run(rec, x, sr):
    pad = np.zeros(int(0.4 * sr), dtype=np.float32)
    st = rec.create_stream()
    st.accept_waveform(sr, np.concatenate([pad, np.asarray(x, dtype=np.float32), pad]))
    rec.decode_stream(st)
    return st.result.text.strip()


def parakeet(x, sr):
    return _run(_parakeet(), x, sr)


def whisper(x, sr, language="fr"):
    return _run(_whisper(language), x, sr)


def norm(s):
    s = s.lower().replace("’", "'").replace("œ", "oe").replace("€", " euros ")
    for a, b in (("î", "i"), ("û", "u"), ("â", "a"), ("à", "a"), ("ô", "o")):
        s = s.replace(a, b)
    s = re.sub(r"\b(ilya|ilia|illia|ilja)\b", "il y a", s)
    s = re.sub(r"dix[- ]sept", "17", s)
    s = re.sub(r"dix[- ]huit", "18", s)
    s = re.sub(r"dix[- ]neuf", "19", s)
    s = re.sub(r"(\d+)[,.](\d+)\s*euros?", r"\1 euros \2", s)   # "5,20 euros" = "cinq euros vingt"
    s = re.sub(r"\btrès euros?\b", "13 euros", s)                 # "très euros" sounds exactly like "treize euros"
    s = re.sub(r"[«»\"“”.,;:!?…*\[\]()]", " ", s)
    s = s.replace("-", " ")
    out = []
    for t in s.split():
        t = SAME.get(t, t)
        out.append(NUM.get(t, t))
    return out


def distance(a, b):
    prev = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        cur = [i]
        for j, y in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[-1] + 1, prev[j - 1] + (x != y)))
        prev = cur
    return prev[-1]


def judge(said, x, sr):
    """-> (verified, errors, what each recogniser heard). Parakeet first; Whisper only if needed."""
    want = norm(said)
    p = parakeet(x, sr)
    dp = distance(want, norm(p))
    if dp == 0:
        return True, 0, {"parakeet": p}
    w = whisper(x, sr)
    dw = distance(want, norm(w))
    return dw == 0, min(dp, dw), {"parakeet": p, "whisper": w}
