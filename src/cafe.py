"""Café Parlé audio toolkit.

An episode is a timeline of spoken lines and pauses, written as plain function
calls (see ep01.py ... ep05.py). This module supplies the voices, the pauses
sized for a learner to speak in, chapter marks, and a transcript.

Voices (Piper models through sherpa-onnx 1.13.x; everything is brought to 44.1 kHz):
  H     host, English                       en_US-ryan-high      (22.05 kHz native)
  M     the model for the learner's lines   fr_FR-siwis-medium   (22.05 kHz native)
  F, W  the baker / the waiter              fr_FR-tom-medium     (44.1 kHz native)

The voices were chosen by test (bench2.py): siwis and tom were understood by two
speech recognisers far more often than the upmc voices.

Synthesis is random from take to take, so every French line is checked: a take
is kept only if a recogniser writes down exactly the words that were sent to the
voice (hearing.py); otherwise another take is made, up to TAKES. Lines that never
pass are kept at their best take and marked unverified in cache/index.jsonl, to
be looked at by hand (report.py).
"""
import hashlib
import json
import os
import re

import numpy as np
import soundfile as sf

ROOT = os.path.dirname(os.path.abspath(__file__))
VOICES = "/home/claude/voices"
CACHE = os.path.join(ROOT, "cache")
BUILD = os.path.join(ROOT, "build")
SR = 44100
TARGET_RMS = 0.09  # level of the speech-active part of every line

os.makedirs(CACHE, exist_ok=True)
os.makedirs(BUILD, exist_ok=True)

# role -> (model folder, model name, speaker id, voice id used in the cache)
VOICE_DEFS = {
    "H": ("vits-piper-en_US-ryan-high", "en_US-ryan-high", 0, "ryan"),
    "M": ("vits-piper-fr_FR-siwis-medium", "fr_FR-siwis-medium", 0, "siwis"),
    "F": ("vits-piper-fr_FR-tom-medium", "fr_FR-tom-medium", 0, "tom"),
    "W": ("vits-piper-fr_FR-tom-medium", "fr_FR-tom-medium", 0, "tom"),
}
SPEAKER = {"H": "Host", "M": "Vous", "F": "Lui", "W": "Lui"}
TAKES = 6          # attempts at a French line before settling for the best one
HOST_TAKES = 4     # attempts at an English host line before settling for the best one
# The English voice says "croissant" as "kwasa"; this spelling makes it say the word the American way.
HOST_SAY = [(r"\bcroissants\b", "kruh-sahnts"), (r"\bcroissant\b", "kruh-sahnt")]

# What the page shows  ->  what is sent to the voice, where the two must differ
# (quotation marks the voice should not read, or a spelling that fixes a sound).
PRON = {}

_engines = {}
_new_lines = 0


def _engine(voice):
    voice = VOICE_DEFS[voice][3]
    if voice not in _engines:
        import sherpa_onnx

        folder, model, sid, _ = next(v for v in VOICE_DEFS.values() if v[3] == voice)
        d = f"{VOICES}/{folder}"
        cfg = sherpa_onnx.OfflineTtsConfig(
            model=sherpa_onnx.OfflineTtsModelConfig(
                vits=sherpa_onnx.OfflineTtsVitsModelConfig(
                    model=f"{d}/{model}.onnx",
                    lexicon="",
                    data_dir=f"{d}/espeak-ng-data",
                    tokens=f"{d}/tokens.txt",
                ),
                provider="cpu",
                num_threads=2,
                debug=False,
            ),
            rule_fsts="",
            max_num_sentences=1,
        )
        _engines[voice] = (sherpa_onnx.OfflineTts(cfg), sid)
    return _engines[voice]


def _post(x):
    """Trim edge silence, bring the spoken part to one level, fade the edges."""
    x = np.asarray(x, dtype=np.float32)
    peak = float(np.max(np.abs(x))) or 1.0
    loud = np.where(np.abs(x) > 0.02 * peak)[0]
    if len(loud):
        x = x[max(0, loud[0] - int(0.03 * SR)): min(len(x), loud[-1] + int(0.09 * SR))]
    frame = int(0.02 * SR)
    n = len(x) // frame
    if n >= 2:
        rms = np.sqrt((x[: n * frame].reshape(n, frame) ** 2).mean(axis=1))
        active = rms[rms > 0.1 * rms.max()]
        level = float(np.sqrt((active ** 2).mean()))
    else:
        level = float(np.sqrt((x ** 2).mean()))
    x = x * (TARGET_RMS / max(level, 1e-6))
    peak = float(np.max(np.abs(x)))
    if peak > 0.89:
        x = x * (0.89 / peak)
    k = min(int(0.008 * SR), len(x) // 4)
    if k:
        ramp = np.linspace(0, 1, k, dtype=np.float32)
        x[:k] *= ramp
        x[-k:] *= ramp[::-1]
    return x.astype(np.float32)


def cache_key(voice, say, speed):
    voice_id = VOICE_DEFS[voice][3]
    return hashlib.sha1(f"{voice_id}\t{speed:.3f}\t{say}".encode("utf-8")).hexdigest()[:20]


def _take(voice, say, speed):
    engine, sid = _engine(voice)
    audio = engine.generate(say, sid=sid, speed=speed)
    if not len(audio.samples):
        raise RuntimeError(f"no audio for {voice!r}: {say!r}")
    x = np.asarray(audio.samples, dtype=np.float32)
    if audio.sample_rate != SR:
        from math import gcd
        from scipy.signal import resample_poly
        g = gcd(SR, audio.sample_rate)
        x = resample_poly(x, SR // g, audio.sample_rate // g).astype(np.float32)
    return _post(x)


_EN_NUM = {"0": "zero", "1": "one", "2": "two", "3": "three", "4": "four", "5": "five", "6": "six", "7": "seven",
           "8": "eight", "9": "nine", "10": "ten", "11": "eleven", "12": "twelve", "13": "thirteen", "14": "fourteen",
           "15": "fifteen", "16": "sixteen", "17": "seventeen", "18": "eighteen", "19": "nineteen", "20": "twenty",
           "30": "thirty", "50": "fifty", "60": "sixty", "okay": "ok", "oy": "oi", "cafe": "café",
           "recognise": "recognize", "colour": "color", "tea": "t", "are": "r", "aye": "ay", "sene": "scene"}


def _english_words(t):
    t = t.lower().replace("’", "'").replace("-", " ")
    t = re.sub(r"['\"“”]", "", t)
    t = re.sub(r"[^a-z0-9é ]", " ", t)
    return [_EN_NUM.get(w, w) for w in t.split()]


def _english_errors(text, x):
    """Word errors between a host line and what the recogniser heard: (count, rate, heard)."""
    import hearing
    want = _english_words(text)
    heard = hearing.parakeet(x, SR)
    n = hearing.distance(want, _english_words(heard))
    return n, n / max(1, len(want)), heard


def synth(voice, text, speed):
    """Audio for one line. `text` is the display text; PRON may override what is spoken."""
    global _new_lines
    say = PRON.get(text, text)
    if voice == "H":
        for pattern, spoken in HOST_SAY:
            say = re.sub(pattern, spoken, say, flags=re.I)
    key = cache_key(voice, say, speed)
    path = f"{CACHE}/{key}.npy"
    if os.path.exists(path):
        return np.load(path)
    import hearing
    row = {"key": key, "voice": voice, "voice_id": VOICE_DEFS[voice][3], "speed": speed, "say": say, "text": text}
    if voice == "H":
        best = None
        for take in range(1, HOST_TAKES + 1):
            x = _take(voice, say, speed)
            n, rate, heard = _english_errors(text, x)
            if best is None or n < best[0]:
                best = (n, x, heard)
            if n == 0:
                break
        n, x, heard = best
        row.update(verified=n == 0, errors=n, takes=take, heard={"parakeet": heard})
    else:
        best = None
        for take in range(1, TAKES + 1):
            x = _take(voice, say, speed)
            ok, errors, heard = hearing.judge(say, x, SR)
            if best is None or errors < best[0]:
                best = (errors, x, heard)
            if ok:
                break
        errors, x, heard = best
        row.update(verified=errors == 0, errors=errors, takes=take, heard=heard)
    row["dur"] = round(len(x) / SR, 3)
    np.save(path, x)
    with open(f"{CACHE}/index.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")
    _new_lines += 1
    return x


# ------------------------------------------------------------------ timeline
_track, _cues, _chapters = [], [], []
_pos = 0
_meta = {}


def _add(x, speaker=None, text=None):
    global _pos
    if text is not None:
        _cues.append((_pos / SR, (_pos + len(x)) / SR, speaker, text))
    _track.append(x)
    _pos += len(x)


def pause(sec):
    _add(np.zeros(int(sec * SR), dtype=np.float32))


def chapter(title):
    _chapters.append((round(_pos / SR, 3), title))


def repeat_gap(dur):
    """Silence long enough to say a line of length `dur` back, unhurried."""
    return min(5.5, max(1.6, 1.25 * dur + 0.7))


def think_gap(dur, slack=1.4):
    """Silence long enough to recall and say a line of length `dur`."""
    return min(8.0, max(3.0, 1.15 * dur + slack))


def _tone(freq, dur, decay):
    t = np.arange(int(dur * SR)) / SR
    env = np.exp(-t / decay) * np.minimum(1.0, t / 0.005)
    wave = (np.sin(2 * np.pi * freq * t)
            + 0.35 * np.sin(2 * np.pi * 2 * freq * t) * np.exp(-t / (decay * 0.5))
            + 0.12 * np.sin(2 * np.pi * 3 * freq * t) * np.exp(-t / (decay * 0.3)))
    return wave * env


def sting(notes, step=0.17, dur=1.7, level=0.14):
    """A short bell figure that opens and closes every episode."""
    out = np.zeros(int((step * (len(notes) - 1) + dur) * SR), dtype=np.float64)
    for i, freq in enumerate(notes):
        x = _tone(freq, dur, 0.42)
        s = int(i * step * SR)
        out[s: s + len(x)] += x
    out *= level / np.max(np.abs(out))
    k = int(0.35 * SR)
    out[-k:] *= np.linspace(1, 0, k)
    _add(out.astype(np.float32))


E_MAJOR = [659.26, 830.61, 987.77, 1318.51]


def start(number, title, title_en):
    global _track, _cues, _chapters, _pos, _meta, _new_lines
    _track, _cues, _chapters, _pos, _new_lines = [], [], [], 0, 0
    _meta = {"number": number, "title": title, "title_en": title_en}
    chapter("Intro")
    sting(E_MAJOR)
    M("Café Parlé.", speed=1.0, after=0.7)


# --------------------------------------------------------------- speaking
def H(text):
    """A host line in English, then a short beat."""
    _add(synth("H", text, 1.0), "Host", text)
    pause(0.55)


def FR(voice, text, speed=0.85, repeat=1, after=None, inner=0.45):
    """A French line. `text` may be a list of fragments said with a beat between
    them (slow, careful speech). repeat=n: said n times, each followed by a pause
    sized for the learner to say it back. after=sec: that fixed pause instead."""
    if isinstance(text, (list, tuple)):
        parts = []
        for i, frag in enumerate(text):
            parts.append(synth(voice, frag, speed))
            if i < len(text) - 1:
                parts.append(np.zeros(int(inner * SR), dtype=np.float32))
        x = np.concatenate(parts)
        shown = " ".join(text)
    else:
        x = synth(voice, text, speed)
        shown = text
    dur = len(x) / SR
    for _ in range(repeat):
        _add(x, SPEAKER[voice], shown)
        pause(after if after is not None else repeat_gap(dur))
    return dur


def M(text, **kw):
    return FR("M", text, **kw)


def F(text, **kw):
    return FR("F", text, **kw)


def W(text, **kw):
    return FR("W", text, **kw)


def teach(intro, fr, repeat=2, voice="M", **kw):
    """The host says what it means; the French voice says it; the learner repeats."""
    H(intro)
    FR(voice, fr, repeat=repeat, **kw)


def drill(cue, answer, speed=0.9, quick=False):
    """English cue, silence for the learner's French, the model answer, silence to say it again."""
    H(cue)
    x = synth("M", answer, speed)
    dur = len(x) / SR
    pause(max(2.2, 1.0 * dur + 0.9) if quick else think_gap(dur))
    _add(x, SPEAKER["M"], answer)
    pause(max(1.2, 0.9 * dur + 0.4) if quick else repeat_gap(dur))


def hear(fr, en, voice="F", speed=1.0, think=2.6):
    """Listening check: a French line at normal speed, a beat to work it out, the meaning."""
    FR(voice, fr, speed=speed, after=think)
    H(en)


def _unpack(line, default_speed):
    voice, text = line[0], line[1]
    speed = line[2] if len(line) > 2 else default_speed
    return voice, text, speed


def listen(lines, speed=0.85, gap=0.7):
    """Play a scene straight through. A line may carry its own speed as a third item."""
    for line in lines:
        voice, text, sp = _unpack(line, speed)
        if voice == "H":
            H(text)
        else:
            FR(voice, text, speed=sp, after=gap)


def shadow(lines, speed=0.85, only=None):
    """One line at a time, each followed by room to repeat it at once."""
    for line in lines:
        voice, text, _ = _unpack(line, speed)
        if voice == "H" or (only and voice not in only):
            continue
        FR(voice, text, speed=speed, repeat=1)


def your_turn(lines, other_speed=0.9, model_speed=0.9, slack=1.0):
    """A scene with the learner's lines left silent: the other person speaks, the
    learner answers in the pause, then the model answer plays as a check."""
    for line in lines:
        voice = line[0]
        if voice == "H":
            H(line[1])
        elif voice == "M":
            x = synth("M", line[1], model_speed)
            dur = len(x) / SR
            pause(min(8.0, max(2.4, 1.2 * dur + slack)))
            _add(x, SPEAKER["M"], line[1])
            pause(0.9)
        else:
            _, text, sp = _unpack(line, other_speed)
            FR(voice, text, speed=sp, after=0.25)


# ----------------------------------------------------------------- output
def _stamp(t):
    h, rem = divmod(t, 3600)
    m, s = divmod(rem, 60)
    return f"{int(h):02d}:{int(m):02d}:{s:06.3f}"


def finish(summary, phrases):
    """Close the episode and write build/epNN.wav, .json (chapters, notes) and .vtt.
    Loudness and peaks are handled afterwards, in master.py."""
    pause(0.4)
    sting(E_MAJOR[::-1])
    pause(0.3)
    audio = np.concatenate(_track)
    n = _meta["number"]
    stem = f"{BUILD}/ep{n:02d}"
    sf.write(f"{stem}.wav", audio, SR)
    with open(f"{stem}.vtt", "w", encoding="utf-8") as f:
        f.write("WEBVTT\n\n")
        for t0, t1, who, text in _cues:
            f.write(f"{_stamp(t0)} --> {_stamp(t1)}\n<v {who}>{text}\n\n")
    info = dict(_meta, duration=round(len(audio) / SR, 3), chapters=_chapters,
                summary=summary, phrases=phrases,
                french_lines=sum(1 for c in _cues if c[2] != "Host"))
    with open(f"{stem}.json", "w", encoding="utf-8") as f:
        json.dump(info, f, ensure_ascii=False, indent=1)
    print(f"ep{n:02d}  {len(audio) / SR / 60:5.1f} min  {len(_chapters)} chapters  "
          f"{len(_cues)} spoken lines  {_new_lines} newly synthesised")
