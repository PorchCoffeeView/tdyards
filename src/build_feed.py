"""Write the podcast feed (RSS 2.0 with Apple's tags) for the mastered episodes.

usage: python3 build_feed.py <base-url> [out-dir]
  <base-url> is where the files will be reachable, e.g.
  https://raw.githubusercontent.com/OWNER/REPO/BRANCH   (no trailing slash)

Apple Podcasts follows this feed with Library > ... > Follow a Show by URL.
<itunes:type>serial</itunes:type> makes it list episode 1 first; <itunes:block> keeps
the show out of public directories.
"""
import datetime
import json
import os
import sys
from email.utils import format_datetime
from xml.sax.saxutils import escape

ROOT = os.path.dirname(os.path.abspath(__file__))
SHOW = "Café Parlé"
TAGLINE = "French you say out loud"
ABOUT = ("A spoken French course for complete beginners, in short episodes. You hear a scene, the host takes it apart "
         "in English, and you say every line out loud in the pauses. Season 1 is week 1: the café and the bakery.")
# one episode a day, ending on the day the season was built; serial shows are listed oldest first
FIRST_DAY = datetime.datetime(2026, 12, 10, 12, 0, 0, tzinfo=datetime.timezone.utc)


def notes_html(ep):
    rows = "".join(f"<li><b>{escape(fr)}</b> — {escape(en)}</li>" for fr, en in ep["phrases"])
    marks = "".join(f"<li>{int(t // 60)}:{int(t % 60):02d} {escape(title)}</li>" for t, title in ep["chapter_list"])
    return (f"<p>{escape(ep['summary'])}</p>"
            f"<p>Speak out loud in every pause. If a pause is too short, pause the player; "
            f"if the French is too fast, set the playback speed to 0.75.</p>"
            f"<p><b>In this episode</b></p><ul>{rows}</ul>"
            f"<p><b>Sections</b></p><ul>{marks}</ul>")


def main():
    base = sys.argv[1].rstrip("/")
    out_dir = sys.argv[2] if len(sys.argv) > 2 else f"{ROOT}/out"
    episodes = json.load(open(f"{ROOT}/out/episodes.json", encoding="utf-8"))
    items = []
    for ep in episodes:
        n = ep["number"]
        when = FIRST_DAY + datetime.timedelta(days=n - 1)
        html = notes_html(ep)
        items.append(f"""    <item>
      <title>{escape(ep['title'])} ({escape(ep['title_en'])})</title>
      <itunes:title>{escape(ep['title'])} ({escape(ep['title_en'])})</itunes:title>
      <guid isPermaLink="false">cafe-parle-s01e{n:02d}</guid>
      <pubDate>{format_datetime(when, usegmt=True)}</pubDate>
      <enclosure url="{base}/{ep['file']}" length="{ep['bytes']}" type="audio/mpeg"/>
      <itunes:duration>{int(round(ep['seconds']))}</itunes:duration>
      <itunes:season>1</itunes:season>
      <itunes:episode>{n}</itunes:episode>
      <itunes:episodeType>full</itunes:episodeType>
      <itunes:explicit>false</itunes:explicit>
      <itunes:summary>{escape(ep['summary'])}</itunes:summary>
      <description><![CDATA[{html}]]></description>
      <content:encoded><![CDATA[{html}]]></content:encoded>
      <podcast:transcript url="{base}/transcripts/ep{n:02d}.vtt" type="text/vtt" language="en"/>
    </item>""")
    built = format_datetime(FIRST_DAY + datetime.timedelta(days=len(episodes) - 1), usegmt=True)
    feed = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"
     xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd"
     xmlns:content="http://purl.org/rss/1.0/modules/content/"
     xmlns:atom="http://www.w3.org/2005/Atom"
     xmlns:podcast="https://podcastindex.org/namespace/1.0">
  <channel>
    <title>{SHOW}</title>
    <link>{base}/README.md</link>
    <atom:link href="{base}/feed.xml" rel="self" type="application/rss+xml"/>
    <language>en</language>
    <description>{escape(ABOUT)}</description>
    <itunes:subtitle>{TAGLINE}</itunes:subtitle>
    <itunes:summary>{escape(ABOUT)}</itunes:summary>
    <itunes:author>{SHOW}</itunes:author>
    <itunes:type>serial</itunes:type>
    <itunes:explicit>false</itunes:explicit>
    <itunes:block>Yes</itunes:block>
    <itunes:category text="Education">
      <itunes:category text="Language Learning"/>
    </itunes:category>
    <itunes:image href="{base}/cover.jpg"/>
    <image>
      <url>{base}/cover.jpg</url>
      <title>{SHOW}</title>
      <link>{base}/README.md</link>
    </image>
    <lastBuildDate>{built}</lastBuildDate>
    <generator>Café Parlé build scripts</generator>
{chr(10).join(items)}
  </channel>
</rss>
"""
    os.makedirs(out_dir, exist_ok=True)
    with open(f"{out_dir}/feed.xml", "w", encoding="utf-8") as f:
        f.write(feed)
    print(f"feed.xml: {len(episodes)} episodes, {len(feed.encode('utf-8'))} bytes, base {base}")

    rows = "\n".join(f"| {ep['number']} | [{ep['title']}]({ep['file']}) | {ep['title_en']} | "
                     f"{int(ep['seconds'] // 60)}:{int(ep['seconds'] % 60):02d} |" for ep in episodes)
    readme = f"""# {SHOW}

{TAGLINE}. {ABOUT}

## Follow it in Apple Podcasts

1. Copy this address: `{base}/feed.xml`
2. On iPhone: Podcasts > Library > the ... button > Follow a Show by URL... > paste > Follow.

The show is not in Apple's directory; it only appears for people who add this address.
Other podcast apps that accept a feed address (Overcast, Pocket Casts) work the same way.

## Season 1: the café and the bakery

| # | Episode | In English | Length |
| --- | --- | --- | --- |
{rows}

## How to use an episode

- Speak out loud in every pause. Listening alone does not work.
- If a pause is too short, pause the player. If the French is too fast, set the speed to 0.75.
- Every episode has chapters (scene, new phrases, drills, role-play), so you can jump back to a section.
- Play each episode twice before moving on; the second pass is where it sticks.
- Keep any "trim silence" feature off: the silences are where you speak.

## How it is made

The scripts in `src/` write each episode as a timeline of spoken lines and pauses and render it with
synthetic voices (Piper models run through sherpa-onnx): `fr_FR-siwis-medium` models the learner's
lines, `fr_FR-tom-medium` plays the baker and the waiter, `en_US-ryan-high` is the host.

Synthetic voices mispronounce now and then, so every French line is transcribed by two speech
recognisers and kept only if one of them writes down exactly the intended words; otherwise the line
is synthesised again. `src/report.py` and `src/final_check.py` print the results. The voices are clear
but not native speakers: treat them as a model for the words and the rhythm, and keep listening to
real French as well.
"""
    with open(f"{out_dir}/README.md", "w", encoding="utf-8") as f:
        f.write(readme)


if __name__ == "__main__":
    main()
