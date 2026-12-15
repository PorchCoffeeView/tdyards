"""Verification report for the lines the five episodes actually use.

Every line was transcribed when it was synthesised (cafe.synth). This re-reads what the
recognisers heard, applies the current spelling rules, and lists what is still unconfirmed.
"""
import json, os, re, runpy
import numpy as np
import cafe, hearing

# Looked at by hand: the recognisers wrote a near-homophone, the phonemes sent to the voice are right.
ACCEPTED = {
    "Deux croissants. Ça fait deux euros cinquante.": "heard 'de croissants': deux and de are near-identical in French",
}

used = []
def spy(voice, text, speed):
    say = cafe.PRON.get(text, text)
    if voice == "H":
        for pattern, spoken in cafe.HOST_SAY:
            say = re.sub(pattern, spoken, say, flags=re.I)
    used.append((cafe.cache_key(voice, say, speed), voice, text))
    return np.zeros(100, dtype=np.float32)
cafe.synth = spy
cafe.finish = lambda **kw: None
for n in range(1, 6):
    runpy.run_path(f"{cafe.ROOT}/ep{n:02d}.py")
rows = {}
for line in open(f"{cafe.CACHE}/index.jsonl", encoding="utf-8"):
    r = json.loads(line); rows[r["key"]] = r
keys = {k for k, _, _ in used}
assert all(k in rows and os.path.exists(f"{cafe.CACHE}/{k}.npy") for k in keys), "a used line is missing from the cache"
fr_ok = fr_acc = en_ok = 0; fr_bad, en_bad = [], []
for k in sorted(keys):
    r = rows[k]
    if r["voice"] == "H":
        n = min(hearing.distance(cafe._english_words(r["text"]), cafe._english_words(h)) for h in r["heard"].values())
        if n == 0: en_ok += 1
        else: en_bad.append((n, r))
    else:
        n = min(hearing.distance(hearing.norm(r["say"]), hearing.norm(h)) for h in r["heard"].values())
        if n == 0: fr_ok += 1
        elif r["say"] in ACCEPTED: fr_acc += 1
        else: fr_bad.append((n, r))
for n, r in fr_bad:
    print(f"FRENCH UNCONFIRMED {r['voice_id']} x{r['speed']} {r['say']!r} -> {r['heard']}")
for n, r in en_bad:
    print(f"host diff [{n}] said : {r['text']}\n              heard: {r['heard']['parakeet']}")
fr_total = fr_ok + fr_acc + len(fr_bad)
retakes = sum(1 for k in keys if rows[k]["voice"] != "H" and rows[k]["takes"] > 1)
print(f"\nFrench lines in use: {fr_total}; confirmed by a recogniser: {fr_ok}; accepted on review: {fr_acc}; unconfirmed: {len(fr_bad)}; needed a retake: {retakes}")
print(f"Host lines in use:   {en_ok + len(en_bad)}; word-for-word: {en_ok}; with differences listed above: {len(en_bad)}")
json.dump({"french_total": fr_total, "french_confirmed": fr_ok, "french_accepted": fr_acc, "french_unconfirmed": len(fr_bad),
           "french_retaken": retakes, "host_total": en_ok + len(en_bad), "host_exact": en_ok}, open(f"{cafe.BUILD}/verification.json", "w"))
