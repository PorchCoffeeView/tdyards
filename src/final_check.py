"""End-to-end check of the finished MP3s.

Decode each MP3, cut out every French line at the time the transcript gives for it, and have the
recognisers transcribe it. This checks the final files (after mastering and MP3 encoding), and that
the transcript times match the audio.
"""
import json, re, runpy, subprocess, sys
import numpy as np
import cafe, hearing

real = cafe.synth
cafe.synth = lambda voice, text, speed: np.zeros(100, dtype=np.float32)
cafe.finish = lambda **kw: None
for n in range(1, 6):
    runpy.run_path(f"{cafe.ROOT}/ep{n:02d}.py")       # fills cafe.PRON
episodes = json.load(open(f"{cafe.ROOT}/out/episodes.json", encoding="utf-8"))
total = ok = 0
problems = []
only = {int(a) for a in sys.argv[1:]}
for ep in episodes:
    if only and ep["number"] not in only:
        continue
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f"{cafe.ROOT}/out/{ep['file']}", "-map", "0:a", "-f", "f32le",
                          "-ac", "1", "-ar", "44100", "-"], capture_output=True).stdout
    audio = np.frombuffer(raw, dtype=np.float32)
    cues = re.findall(r"(\d+):(\d+):([\d.]+) --> (\d+):(\d+):([\d.]+)\n<v ([^>]+)>(.*)",
                      open(f"{cafe.BUILD}/ep{ep['number']:02d}.vtt", encoding="utf-8").read())
    n_ok = n_all = 0
    for h1, m1, s1, h2, m2, s2, who, text in cues:
        if who == "Host":
            continue
        t0 = int(h1) * 3600 + int(m1) * 60 + float(s1); t1 = int(h2) * 3600 + int(m2) * 60 + float(s2)
        seg = audio[max(0, int((t0 - 0.12) * 44100)): int((t1 + 0.12) * 44100)]
        say = text
        for shown, spoken in cafe.PRON.items():
            say = say.replace(shown, spoken)
        good, errors, heard = hearing.judge(say, seg, 44100)
        n_all += 1; n_ok += good
        if not good:
            problems.append((ep["number"], f"{int(t0 // 60)}:{t0 % 60:04.1f}", who, text, heard))
    total += n_all; ok += n_ok
    print(f"episode {ep['number']}: {n_ok}/{n_all} French lines heard word for word in the finished MP3 "
          f"(file {len(audio) / 44100 / 60:.1f} min)"); sys.stdout.flush()
print()
seen = {}
for n, t, who, text, heard in problems:
    seen.setdefault(text, []).append((n, t, heard))
for text, where in seen.items():
    n, t, heard = where[0]
    print(f"  {len(where)}x  first at ep{n} {t}  {text!r}\n        heard: " + " | ".join(f"{k[0]}: {v}" for k, v in heard.items()))
print(f"\nTOTAL {ok}/{total} French lines confirmed in the finished files; {len(seen)} distinct lines to look at")
json.dump({"total": total, "confirmed": ok, "distinct_unconfirmed": len(seen)}, open(f"{cafe.BUILD}/final_check.json", "w"))
