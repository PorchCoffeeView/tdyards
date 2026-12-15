"""Café Parlé 02: À la boulangerie  (Week 1, Core 2)."""
from cafe import *

start(2, "À la boulangerie", "At the bakery")

SCENE = [
    ("F", "Bonjour !"),
    ("M", "Bonjour. Je voudrais une baguette, s'il vous plaît."),
    ("F", "Une baguette. Et avec ça ?"),
    ("M", "Vous avez des croissants ?"),
    ("F", "Oui, bien sûr."),
    ("M", "Alors, je prends deux croissants et un pain au chocolat."),
    ("F", "Très bien. C'est tout ?"),
    ("M", "Oui, c'est tout. C'est combien ?"),
    ("F", "Ça fait cinq euros vingt."),
    ("M", "Voilà."),
    ("F", "Merci. Bonne journée !"),
    ("M", "Merci, au revoir !"),
]

H("Episode two. Today you're at the bakery. You'll ask what they have, say what you'll take, "
  "and understand prices up to twenty euros. "
  "First, a warm-up from last time. I say it in English; you say it in French, out loud, in the pause. "
  "Then you'll hear the answer.")

chapter("Warm-up")
drill("Hello.", "Bonjour.")
drill("I'd like a coffee, please.", "Je voudrais un café, s'il vous plaît.")
drill("A croissant, please.", "Un croissant, s'il vous plaît.")
drill("How much is it?", "C'est combien ?")
drill("That's all.", "C'est tout.")
drill("To take away.", "À emporter.")
drill("Thank you, have a good day.", "Merci, bonne journée.")
H("Now count from one to ten.")
pause(8.0)
M("Un, deux, trois, quatre, cinq, six, sept, huit, neuf, dix.", speed=0.9, after=1.0)

chapter("The scene")
H("Now, the bakery. Listen to the whole scene first. You won't understand all of it yet. That's fine.")
pause(0.5)
listen(SCENE)
pause(0.6)
H("Once more.")
listen(SCENE)
pause(0.8)

chapter("New phrases")
H("Let's take it apart. You know how to ask for a coffee. A baguette works the same way. Now repeat.")
M("Je voudrais une baguette.", repeat=2)
teach("Now a new question: 'do you have'. Listen for the z sound in the middle. The two words are linked.",
      "Vous avez.")
teach("Do you have croissants? The little word before 'croissants' means 'some'.", "Vous avez des croissants ?")
H("He answers: yes, of course.")
F("Oui, bien sûr.", after=1.2)
teach("Now you say it.", "Oui, bien sûr.")
teach("And the opposite: no, thank you.", "Non, merci.", repeat=1)
teach("Next: 'I'll take'. It's a little more direct than 'I would like', and you'll hear it all the time.",
      "Je prends.")
teach("I'll take two croissants.", "Je prends deux croissants.")
teach("A chocolate croissant. In French it's literally 'bread with chocolate'.", "Un pain au chocolat.")
teach("I'll take a chocolate croissant.", "Je prends un pain au chocolat.", repeat=1)
teach("One small word that buys you thinking time. It means 'so', or 'well then'.", "Alors.")
teach("So, I'll take two croissants and a chocolate croissant.",
      "Alors, je prends deux croissants et un pain au chocolat.")
pause(0.6)

chapter("Numbers 11 to 20")
H("Now the numbers from eleven to twenty. You need them for prices. Repeat each group. Eleven, twelve, thirteen.")
M("Onze, douze, treize.", repeat=2)
H("Fourteen, fifteen, sixteen.")
M("Quatorze, quinze, seize.", repeat=2)
H("Seventeen, eighteen, nineteen. They are simply 'ten-seven', 'ten-eight', 'ten-nine'.")
M("Dix-sept, dix-huit, dix-neuf.", repeat=2)
H("And twenty. It's one short nasal sound; the last two letters are silent. Nineteen, twenty.")
M("Dix-neuf, vingt.", repeat=2)
H("All ten, in two halves, a little faster.")
M("Onze, douze, treize, quatorze, quinze.", speed=0.95, repeat=1)
M("Seize, dix-sept, dix-huit, dix-neuf, vingt.", speed=0.95, repeat=1)
pause(0.6)

chapter("Prices")
H("Now, prices. The word 'euros' starts with a vowel, so the number links onto it. Now repeat: two euros.")
M("Deux euros.", repeat=1)
teach("Three euros.", "Trois euros.", repeat=1)
teach("Ten euros.", "Dix euros.", repeat=1)
teach("Twelve euros.", "Douze euros.", repeat=1)
teach("Twenty euros. Here the silent t comes back to life.", "Vingt euros.", repeat=1)
teach("One bonus word, because so many prices end in it: fifty.", "Cinquante.")
teach("Four euros fifty.", "Quatre euros cinquante.", repeat=1)
H("Now I say a price in English. You say it in French.")
for cue, ans in [("Eleven euros.", "Onze euros."), ("Nineteen euros.", "Dix-neuf euros."),
                 ("Thirteen euros.", "Treize euros."), ("Sixteen euros.", "Seize euros."),
                 ("Eighteen euros.", "Dix-huit euros."), ("Fourteen euros.", "Quatorze euros."),
                 ("Twenty euros.", "Vingt euros."), ("Seventeen euros fifty.", "Dix-sept euros cinquante.")]:
    drill(cue, ans, speed=1.0, quick=True)
pause(0.6)

chapter("Prices by ear")
H("Now the real skill: understanding a price when you hear it at normal speed. "
  "He says the price. In the pause, say the number in English. Then I'll tell you.")
for fr, en in [("Ça fait onze euros.", "Eleven euros."),
               ("Ça fait dix-sept euros.", "Seventeen euros."),
               ("Ça fait treize euros.", "Thirteen euros."),
               ("Ça fait dix-neuf euros.", "Nineteen euros."),
               ("Ça fait quatorze euros cinquante.", "Fourteen fifty."),
               ("Ça fait vingt euros.", "Twenty euros."),
               ("Ça fait douze euros vingt.", "Twelve twenty."),
               ("Ça fait dix-huit euros.", "Eighteen euros.")]:
    hear(fr, en)
pause(0.6)

chapter("Build sentences")
H("Now you build sentences. English from me, French from you, then the answer. Say the answer once more after it.")
for cue, ans in [
    ("I'd like a baguette, please.", "Je voudrais une baguette, s'il vous plaît."),
    ("Do you have croissants?", "Vous avez des croissants ?"),
    ("Do you have baguettes?", "Vous avez des baguettes ?"),
    ("I'll take two croissants.", "Je prends deux croissants."),
    ("I'll take a chocolate croissant.", "Je prends un pain au chocolat."),
    ("I'll take a baguette and two croissants.", "Je prends une baguette et deux croissants."),
    ("Yes, of course.", "Oui, bien sûr."),
    ("It comes to twelve euros.", "Ça fait douze euros."),
    ("It comes to fourteen euros.", "Ça fait quatorze euros."),
    ("Three croissants and a coffee, please.", "Trois croissants et un café, s'il vous plaît."),
    ("So, I'll take four croissants. That's all.", "Alors, je prends quatre croissants. C'est tout."),
    ("Yes, that's all. How much is it?", "Oui, c'est tout. C'est combien ?"),
]:
    drill(cue, ans)
pause(0.6)

chapter("Sound: the nasal vowels")
H("Today's sound: the nasal vowels. French has three main ones, and English has none. The trick: "
  "let the air go through your nose, and never pronounce the letter n. "
  "The first one is in 'twenty euros', 'very good' and 'a chocolate croissant'. Listen, and copy.")
for w in ["Vingt euros.", "Très bien.", "Un pain au chocolat."]:
    M(w, repeat=1)
H("The second one is in 'hello', 'how much is it' and 'eleven euros'.")
for w in ["Bonjour.", "C'est combien ?", "Onze euros."]:
    M(w, repeat=1)
H("And the third is in 'a croissant', 'I'll take', and 'fifty'.")
for w in ["Un croissant.", "Je prends.", "Cinquante."]:
    M(w, repeat=1)
H("All of them in one sentence. Go slowly.")
M("Bonjour, je prends un pain et cinq croissants.", speed=0.8, repeat=2)
pause(0.6)

chapter("Shadowing")
H("Now, shadowing: one line at a time. Repeat each line at once, copying the melody.")
shadow(SCENE)
H("Now the scene with your lines left silent. Say your line in the pause, then you'll hear it, to check.")
your_turn(SCENE)
pause(0.6)

chapter("Role-play")
H("Role-play. You want a baguette and three croissants. He will ask 'anything else?' more than once. "
  "When you have everything, say that's all, and ask the price. "
  "Answer in the pauses. After each pause you'll hear a model answer.")
ROLEPLAY = [
    ("F", "Bonjour !"),
    ("M", "Bonjour. Je voudrais une baguette, s'il vous plaît."),
    ("F", "Une baguette. Et avec ça ?"),
    ("M", "Vous avez des croissants ?"),
    ("F", "Oui, bien sûr."),
    ("M", "Alors, je prends trois croissants."),
    ("F", "Trois croissants. Et avec ça ?"),
    ("M", "C'est tout, merci. C'est combien ?"),
    ("F", "Ça fait cinq euros dix."),
    ("M", "Voilà."),
    ("F", "Merci. Bonne journée !"),
    ("M", "Merci, bonne journée, au revoir !"),
]
your_turn(ROLEPLAY, other_speed=0.9, model_speed=0.9, slack=1.0)
H("Once more, faster.")
your_turn(ROLEPLAY, other_speed=1.05, model_speed=1.0, slack=0.6)
pause(0.6)

chapter("At natural speed")
H("Now the first scene again, at natural speed. Just listen, and notice how much more you catch than a quarter of an hour ago.")
listen(SCENE, speed=1.05, gap=0.5)
pause(0.6)

chapter("Three sentences of the day")
H("The three sentences of the day. Say each one after me.")
M("Vous avez des croissants ?", repeat=1)
M("Je prends une baguette et deux croissants.", repeat=1)
M("Ça fait douze euros.", repeat=1)
H("That's episode two. Next time: a café terrace in the evening. You'll order drinks for two, "
  "say that something is good, and ask for the bill.")
F("À bientôt !", speed=1.0, after=0.6)

finish(
    summary="At the bakery: ask what they have, say what you'll take, and understand prices up to twenty euros. "
            "Numbers 11 to 20, and the three nasal vowels.",
    phrases=[
        ("Vous avez des croissants ?", "Do you have croissants?"),
        ("Oui, bien sûr.", "Yes, of course."),
        ("Je prends deux croissants.", "I'll take two croissants."),
        ("un pain au chocolat", "a chocolate croissant"),
        ("Alors, ...", "So, ... (buys you thinking time)"),
        ("onze, douze, treize, quatorze, quinze, seize, dix-sept, dix-huit, dix-neuf, vingt", "11 to 20"),
        ("Non, merci.", "No, thank you."),
        ("cinquante", "fifty"),
        ("Ça fait douze euros vingt.", "That comes to 12.20."),
        ("Sound: vingt, bien, pain / bonjour, combien, onze / croissant, je prends, cinquante", "the three nasal vowels"),
    ],
)
