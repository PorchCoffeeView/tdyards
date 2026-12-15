"""Café Parlé 01: Un café, s'il vous plaît  (Week 1, Core 1)."""
from cafe import *

start(1, "Un café, s'il vous plaît", "A coffee, please")

SCENE = [
    ("F", "Bonjour !"),
    ("M", "Bonjour. Je voudrais un café, s'il vous plaît."),
    ("F", ["Un café.", "Et avec ça ?"]),
    ("M", "Un croissant, s'il vous plaît."),
    ("F", "Très bien. C'est tout ?"),
    ("M", "Oui, c'est tout. C'est combien ?"),
    ("F", "Ça fait quatre euros cinquante."),
    ("M", "Voilà. Merci."),
    ("F", "Merci à vous. Bonne journée !"),
    ("M", "Bonne journée, au revoir !"),
]

H("Welcome to episode one. Today you walk into a bakery in Paris and order a coffee and a croissant. "
  "You'll hear the scene first. Then we take it apart, and you say every piece yourself. "
  "Whenever you hear a pause, that's your cue: speak out loud, even if it feels silly. Listening alone doesn't work.")

chapter("The scene")
H("Here's the scene, at slow speed. Just listen.")
pause(0.6)
listen(SCENE)
pause(0.6)
H("Once more.")
listen(SCENE)
pause(0.8)

chapter("New phrases")
H("Let's take it apart. The most important word in French is the word for hello. It's also the password: "
  "you say it before anything else, every single time, or you've been rude before you've started. "
  "Listen, then repeat in the pause.")
M("Bonjour.", repeat=2)
teach("Now, 'I would like'. This is the politest way to ask for anything, and it works with everything. Now repeat.",
      "Je voudrais.")
teach("A coffee.", "Un café.")
teach("Put them together. I would like a coffee.", "Je voudrais un café.")
teach("The word for please. In French it's three words, said as one.", "S'il vous plaît.")
teach("The whole thing. I would like a coffee, please.", "Je voudrais un café, s'il vous plaît.")
H("Now the baker's side. He'll ask 'anything else?'. Literally, 'and with that?'. "
  "You'll hear this at every counter in France. Listen.")
F("Et avec ça ?", after=1.4)
teach("Say it too, so your ear locks onto it.", "Et avec ça ?", repeat=1)
teach("A croissant. The o-i in the middle sounds like 'wa', and the final t is silent.", "Un croissant.")
teach("A croissant, please.", "Un croissant, s'il vous plaît.", repeat=1)
teach("'That's all'. The first word means 'it is', or 'that is'. You'll say it a hundred times a day.", "C'est tout.")
teach("'How much is it?'. Same first word, then the word for 'how much'.", "C'est combien ?")
H("He answers with 'that makes', then the number. Listen: that makes four euros fifty.")
F("Ça fait quatre euros cinquante.", after=1.4)
teach("'Here you go', as you hand over the money.", "Voilà.")
teach("And the exit ritual, which is as fixed as the entry one. Thank you.", "Merci.", repeat=1)
teach("Have a good day.", "Bonne journée.")
teach("Goodbye.", "Au revoir.")
teach("All together. Thank you, have a good day, goodbye.", "Merci, bonne journée, au revoir.")
pause(0.6)

chapter("Numbers 1 to 10")
H("Numbers one to ten, in three groups. Repeat each group.")
for group in ["Un, deux, trois.", "Quatre, cinq, six.", "Sept, huit, neuf, dix."]:
    M(group, repeat=2)
H("Now all ten in two halves, a little faster.")
M("Un, deux, trois, quatre, cinq.", speed=0.95, repeat=1)
M("Six, sept, huit, neuf, dix.", speed=0.95, repeat=1)
H("And with something to count. Two coffees. Three croissants.")
M("Deux cafés.", repeat=1)
M("Trois croissants.", repeat=1)
pause(0.6)

chapter("Un or une")
H("One more thing before the drills. Every French noun is either masculine or feminine, and you learn the gender "
  "with the word. The word for 'a' changes: one form for masculine words, another for feminine ones. "
  "Now repeat: a coffee, a croissant. Both are masculine.")
M("Un café. Un croissant.", repeat=1)
H("A baguette, a beer. Both are feminine.")
M("Une baguette. Une bière.", repeat=1)
pause(0.6)

chapter("Build sentences")
H("Now you build sentences. I'll say something in English. In the pause, say it in French, out loud. "
  "Then you'll hear the answer. Say it once more after it.")
DRILLS = [
    ("I'd like a coffee, please.", "Je voudrais un café, s'il vous plaît."),
    ("I'd like a croissant.", "Je voudrais un croissant."),
    ("I'd like a baguette.", "Je voudrais une baguette."),
    None,
    ("A coffee and a croissant, please.", "Un café et un croissant, s'il vous plaît."),
    ("Two coffees, please.", "Deux cafés, s'il vous plaît."),
    ("How much is it?", "C'est combien ?"),
    ("That's all.", "C'est tout."),
    ("That's all, thank you.", "C'est tout, merci."),
    ("It comes to three euros.", "Ça fait trois euros."),
    ("Hello, I'd like two croissants and a coffee, please.",
     "Bonjour, je voudrais deux croissants et un café, s'il vous plaît."),
    ("Have a good day, goodbye.", "Bonne journée, au revoir."),
]
for d in DRILLS:
    if d is None:
        teach("One new word: 'and'. It's the short word in the middle. A coffee and a croissant.",
              "Un café et un croissant.")
        continue
    drill(*d)
pause(0.6)

chapter("Shadowing")
H("Now, shadowing: you'll hear the scene one line at a time. Repeat each line immediately, copying the melody, "
  "not just the words.")
shadow(SCENE)
H("Now the scene with your lines left silent. When it's your turn, say your line. Then you'll hear it, to check.")
your_turn(SCENE)
pause(0.6)

chapter("Role-play")
H("Last exercise: you're on your own. You walk in, and you want a coffee and two croissants. "
  "Answer the baker in the pauses. After each pause you'll hear a model answer. "
  "One curveball: he may ask 'for here, or to go?'. Listen to the question.")
F("Sur place ou à emporter ?", after=1.2)
H("'For here' is the first part, 'to go' is the second. You'll answer: to go.")
M("À emporter.", repeat=2)
H("Here we go.")
ROLEPLAY = [
    ("F", "Bonjour !"),
    ("M", "Bonjour. Je voudrais un café, s'il vous plaît."),
    ("F", "Un café. Et avec ça ?"),
    ("M", "Deux croissants, s'il vous plaît."),
    ("F", "Sur place ou à emporter ?"),
    ("M", "À emporter."),
    ("F", "Ça fait cinq euros vingt."),
    ("M", "Voilà. Merci."),
    ("F", "Merci à vous. Bonne journée !"),
    ("M", "Bonne journée, au revoir !"),
]
your_turn(ROLEPLAY, other_speed=0.85, model_speed=0.9, slack=1.0)
H("Once more, faster.")
your_turn(ROLEPLAY, other_speed=1.0, model_speed=1.0, slack=0.6)
pause(0.6)

chapter("At natural speed")
H("Now the scene at natural speed, the way you'll actually hear it in Paris. Just listen, and notice how much you get.")
listen(SCENE, speed=1.05, gap=0.5)
pause(0.6)

chapter("Quick-fire review")
H("Quick-fire review. The same sentences, in a new order, with shorter pauses. Off you go.")
plain = [d for d in DRILLS if d is not None]
for i in [6, 0, 10, 2, 7, 4, 1, 9, 5, 8, 3]:
    drill(*plain[i], speed=1.0, quick=True)
pause(0.6)

chapter("Pronunciation")
H("Three pronunciation notes. First, 'I would like': the r is a soft scrape at the back of the throat, "
  "not an English r, and the word ends like the e in 'bet'. Listen and copy.")
M("Je voudrais.", repeat=2)
H("Second, 'croissant': the final t is silent, and the last vowel goes through the nose.")
M("Croissant.", repeat=2)
H("Third, the word for 'a': it's a nasal vowel. There is no n sound at the end.")
M("Un café.", repeat=2)
pause(0.6)

chapter("Three sentences of the day")
H("The three sentences of the day. Say each one after me.")
M("Bonjour, je voudrais un café, s'il vous plaît.", repeat=1)
M("C'est combien ?", repeat=1)
M("Merci, bonne journée.", repeat=1)
H("That's episode one. Play it once more before you move on: the second pass is where it sticks. "
  "Next time: the bakery, and the numbers up to twenty.")
F("À bientôt !", speed=1.0, after=0.6)

finish(
    summary="You walk into a bakery in Paris and order a coffee and a croissant. The greeting ritual, "
            "asking politely, asking the price, numbers 1 to 10, and your first curveball: for here or to go?",
    phrases=[
        ("Bonjour.", "Hello. Say it first, every time."),
        ("Je voudrais un café, s'il vous plaît.", "I'd like a coffee, please."),
        ("Et avec ça ?", "Anything else?"),
        ("Un croissant / une baguette", "a croissant / a baguette"),
        ("C'est tout.", "That's all."),
        ("C'est combien ?", "How much is it?"),
        ("Ça fait quatre euros cinquante.", "That comes to 4.50."),
        ("Voilà.", "Here you go."),
        ("Sur place ou à emporter ?", "For here or to go?"),
        ("Merci, bonne journée, au revoir.", "Thanks, have a good day, goodbye."),
        ("un, deux, trois, quatre, cinq, six, sept, huit, neuf, dix", "1 to 10"),
    ],
)
