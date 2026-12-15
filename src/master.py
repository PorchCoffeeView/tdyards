"""Master the rendered episodes into podcast MP3s.

For each build/epNN.wav:
  1. measure integrated loudness (EBU R128, via ffmpeg's loudnorm analysis)
  2. apply one fixed gain towards -19 LUFS, then a look-ahead limiter for the few peaks far above
     the speech level. (Apple asks for -16 LUFS; that figure is for stereo. A mono file plays from
     both speakers, so -19 LUFS mono is the same loudness to the ear, and reaching it needs only
     light limiting, which keeps the consonants clean.)
  3. encode MP3: mono, 44.1 kHz, constant 64 kbit/s (constant rate keeps seeking and durations exact)
  4. write ID3 tags, chapter marks and the cover
  5. measure the finished MP3; if it is off target or its true peak is above -1 dBTP (MP3 encoding
     adds a few dB of overshoot), correct once and encode again

Writes out/<file>.mp3 and out/episodes.json (sizes, durations, loudness) for the feed builder.
"""
import json
import os
import re
import subprocess

ROOT = os.path.dirname(os.path.abspath(__file__))
BUILD, OUT = f"{ROOT}/build", f"{ROOT}/out"
TARGET_I, MAX_TP = -19.0, -1.0
FILES = {1: "Cafe-Parle-01-Un-cafe.mp3", 2: "Cafe-Parle-02-A-la-boulangerie.mp3", 3: "Cafe-Parle-03-En-terrasse.mp3",
         4: "Cafe-Parle-04-Pardon.mp3", 5: "Cafe-Parle-05-Conversation-Lab.mp3"}


def measure(path):
    """(integrated loudness in LUFS, true peak in dBTP) of the audio in `path`."""
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-map", "0:a", "-af",
                        "loudnorm=I=-16:TP=-1:LRA=20:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True)
    m = json.loads(re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", r.stderr, re.S).group(0))
    return float(m["input_i"]), float(m["input_tp"])


def probe(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_chapters",
                        "-show_streams", path], capture_output=True, text=True)
    return json.loads(r.stdout)


def write_chapters(stem, info):
    marks = info["chapters"]
    with open(f"{stem}.ffmeta", "w", encoding="utf-8") as f:
        f.write(";FFMETADATA1\n")
        for i, (t, title) in enumerate(marks):
            end = marks[i + 1][0] if i + 1 < len(marks) else info["duration"]
            for ch in "\\=;#":
                title = title.replace(ch, "\\" + ch)
            f.write(f"[CHAPTER]\nTIMEBASE=1/1000\nSTART={int(t * 1000)}\nEND={int(end * 1000)}\ntitle={title}\n")


def encode(stem, out, n, info, gain, limit_db):
    chain = (f"aformat=sample_fmts=flt,volume={gain:.2f}dB,"
             f"alimiter=limit={10 ** (limit_db / 20):.4f}:attack=5:release=60:asc=0:level=0")
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
                    "-i", f"{stem}.wav", "-i", f"{BUILD}/cover-600.jpg", "-i", f"{stem}.ffmeta",
                    "-map", "0:a", "-map", "1:v", "-map_metadata", "2", "-map_chapters", "2",
                    "-af", chain, "-ar", "44100", "-ac", "1",
                    "-c:a", "libmp3lame", "-b:a", "64k", "-c:v", "copy", "-id3v2_version", "3",
                    "-metadata", f"title={n}. {info['title']}", "-metadata", "artist=Café Parlé",
                    "-metadata", "album=Café Parlé", "-metadata", "album_artist=Café Parlé",
                    "-metadata", f"track={n}/{len(FILES)}", "-metadata", "genre=Podcast", "-metadata", "date=2026",
                    "-metadata", f"comment={info['summary']}",
                    "-metadata:s:v", "title=Album cover", "-metadata:s:v", "comment=Cover (front)", out],
                   check=True)


def main():
    os.makedirs(OUT, exist_ok=True)
    episodes = []
    for n in sorted(FILES):
        stem = f"{BUILD}/ep{n:02d}"
        if not os.path.exists(f"{stem}.wav"):
            continue
        info = json.load(open(f"{stem}.json", encoding="utf-8"))
        write_chapters(stem, info)
        out = f"{OUT}/{FILES[n]}"
        loud, _ = measure(f"{stem}.wav")
        gain, limit_db = TARGET_I - loud + 0.8, -5.0
        for attempt in (1, 2):
            encode(stem, out, n, info, gain, limit_db)
            loud2, peak2 = measure(out)
            if abs(loud2 - TARGET_I) <= 0.6 and peak2 <= MAX_TP:
                break
            gain += 0.7 * (TARGET_I - loud2)
            if peak2 > MAX_TP:
                limit_db -= peak2 - MAX_TP + 0.3
        p = probe(out)
        audio = next(s for s in p["streams"] if s["codec_type"] == "audio")
        ep = dict(number=n, file=FILES[n], bytes=os.path.getsize(out), seconds=round(float(p["format"]["duration"]), 2),
                  chapters=len(p.get("chapters", [])), lufs=loud2, true_peak=peak2,
                  codec=f"{audio['codec_name']} {audio['sample_rate']} Hz {audio['channels']}ch {int(p['format']['bit_rate']) // 1000}k",
                  title=info["title"], title_en=info["title_en"], summary=info["summary"], phrases=info["phrases"],
                  chapter_list=info["chapters"])
        episodes.append(ep)
        print(f"{ep['file']:38} {ep['seconds'] / 60:5.1f} min {ep['bytes'] / 1e6:5.1f} MB {ep['lufs']:6.1f} LUFS "
              f"{ep['true_peak']:5.1f} dBTP  {ep['chapters']} chapters  gain {gain:+.1f} dB, limiter {limit_db:.1f} dB, "
              f"{attempt} pass(es)  {ep['codec']}")
    json.dump(episodes, open(f"{OUT}/episodes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
