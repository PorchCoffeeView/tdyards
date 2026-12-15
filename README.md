# Café Parlé

French you say out loud. A spoken French course for complete beginners, in short episodes. You hear a scene, the host takes it apart in English, and you say every line out loud in the pauses. Season 1 is week 1: the café and the bakery.

## Follow it in Apple Podcasts

1. Copy this address: `https://raw.githubusercontent.com/PorchCoffeeView/tdyards/cafe-parle/feed.xml`
2. On iPhone: Podcasts > Library > the ... button > Follow a Show by URL... > paste > Follow.

The show is not in Apple's directory; it only appears for people who add this address.
Other podcast apps that accept a feed address (Overcast, Pocket Casts) work the same way.

## Season 1: the café and the bakery

| # | Episode | In English | Length |
| --- | --- | --- | --- |
| 1 | [Un café, s'il vous plaît](Cafe-Parle-01-Un-cafe.mp3) | A coffee, please | 13:37 |
| 2 | [À la boulangerie](Cafe-Parle-02-A-la-boulangerie.mp3) | At the bakery | 15:46 |
| 3 | [En terrasse](Cafe-Parle-03-En-terrasse.mp3) | On the café terrace | 16:01 |
| 4 | [Pardon ?](Cafe-Parle-04-Pardon.mp3) | Sorry, what? The repair kit | 15:59 |
| 5 | [Le labo : semaine 1](Cafe-Parle-05-Conversation-Lab.mp3) | Conversation Lab, week 1 | 11:03 |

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
