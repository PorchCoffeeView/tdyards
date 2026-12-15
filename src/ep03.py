"""Café Parlé 03: En terrasse  (Week 1, Core 3)."""
from cafe import *

start(3, "En terrasse", "On the café terrace")

PART1 = [
    ("W", "Bonsoir !"),
    ("M", "Bonsoir. Une table pour deux, s'il vous plaît."),
    ("W", "Bien sûr. Vous désirez ?"),
    ("M", "Un verre de vin rouge et une bière, s'il vous plaît."),
    ("W", "Très bien. Et avec ça ?"),
    ("M", "Une carafe d'eau, s'il vous plaît."),
]
PART2 = [
    ("W", "Ça va ? Tout va bien ?"),
    ("M", "Oui, ça va, merci. C'est très bon."),
    ("W", "Autre chose ?"),
    ("M", "Non, merci. L'addition, s'il vous plaît."),
    ("W", "Bien sûr. Ça fait douze euros."),
    ("M", "Voilà. Merci, bonne soirée !"),
    ("W", "Merci à vous. Bonne soirée, au revoir !"),
]
SCENE = PART1 + [("H", "A little later.")] + PART2

H("Episode three. It's evening, and you're sitting down at a café terrace. "
  "Today you'll order drinks for two, say that something is good, and ask for the bill. "
  "First, the warm-up. English from me, French from you.")

chapter("Warm-up")
drill("Do you have croissants?", "Vous avez des croissants ?")
drill("I'll take a baguette.", "Je prends une baguette.")
drill("Yes, of course.", "Oui, bien sûr.")
drill("It comes to eighteen euros.", "Ça fait dix-huit euros.")
drill("I'd like a coffee and a croissant, please.", "Je voudrais un café et un croissant, s'il vous plaît.")
drill("That's all. How much is it?", "C'est tout. C'est combien ?")
H("Three prices by ear. Say the number in English in the pause.")
hear("Ça fait treize euros.", "Thirteen euros.")
hear("Ça fait dix-sept euros cinquante.", "Seventeen fifty.")
hear("Ça fait huit euros vingt.", "Eight twenty.")

chapter("The scene")
H("Now the terrace. Listen to the whole scene.")
pause(0.5)
listen(SCENE)
pause(0.6)
H("Once more.")
listen(SCENE)
pause(0.8)

chapter("New phrases")
H("Let's take it apart. From about six in the evening, hello becomes 'good evening'. Now repeat.")
M("Bonsoir.", repeat=2)
teach("A table for two. The word in the middle means 'for'.", "Une table pour deux.")
teach("A table for two, please.", "Une table pour deux, s'il vous plaît.", repeat=1)
H("The waiter asks what you'd like. It's a fixed phrase, and you only need to recognize it. Just listen.")
W("Vous désirez ?", after=1.4)
teach("A glass of wine.", "Un verre de vin.")
teach("Red wine. In French the color comes after the noun: 'wine red'.", "Un verre de vin rouge.")
teach("And white. The last letter is silent.", "Un verre de vin blanc.")
teach("Next, a beer. It's a feminine word, so the word for 'a' changes.", "Une bière.")
teach("A jug of tap water. It's free, but it only arrives if you ask for it, this way.",
      "Une carafe d'eau.")
teach("Two more drinks: first, a tea, please.", "Un thé, s'il vous plaît.")
teach("And a coffee with milk.", "Un café crème.")
teach("Red or white? The little word in the middle means 'or'.", "Rouge ou blanc ?")
teach("If the waiter asks you that, the color and 'please' is a complete answer.", "Blanc, s'il vous plaît.", repeat=1)
teach("When you order in a group, start with 'for me'.", "Pour moi.")
teach("For me, a tea.", "Pour moi, un thé.")
H("Later the waiter checks on you. He'll say one of these, or both. They mean 'everything okay?'. Listen.")
W("Ça va ?", after=1.0)
W("Tout va bien ?", after=1.2)
teach("You answer: yes, fine, thanks.", "Oui, ça va, merci.")
teach("It's good.", "C'est bon.", repeat=1)
teach("It's very good.", "C'est très bon.")
H("To say what something is not, French wraps the verb in two little words. Listen: it's a tea.")
M("C'est un thé.", repeat=1)
teach("It's not a tea.", "Ce n'est pas un thé.")
teach("It's not a tea, it's a coffee.", "Ce n'est pas un thé, c'est un café.")
teach("'Is there', and also 'there is'. Three short words, said as one.", "Il y a.")
teach("Is there a table for two?", "Il y a une table pour deux ?")
H("The waiter has a second way to ask 'anything else?'. Just recognize it.")
W("Autre chose ?", after=1.2)
teach("No, thank you.", "Non, merci.", repeat=1)
teach("The bill. In France you always have to ask for it; nobody brings it until you do.", "L'addition.")
teach("The bill, please.", "L'addition, s'il vous plaît.")
teach("And when you leave in the evening: have a good evening.", "Bonne soirée.")
pause(0.6)

chapter("Build sentences")
H("Now you build sentences. English from me, French from you, then the answer. Say the answer once more after it.")
for cue, ans in [
    ("Good evening. A table for two, please.", "Bonsoir. Une table pour deux, s'il vous plaît."),
    ("A glass of red wine, please.", "Un verre de vin rouge, s'il vous plaît."),
    ("A glass of white wine and a beer.", "Un verre de vin blanc et une bière."),
    ("For me, a tea.", "Pour moi, un thé."),
    ("For me, a coffee with milk.", "Pour moi, un café crème."),
    ("A jug of water, please.", "Une carafe d'eau, s'il vous plaît."),
    ("Red or white?", "Rouge ou blanc ?"),
    ("Is there a table for two?", "Il y a une table pour deux ?"),
    ("Yes, fine, thanks.", "Oui, ça va, merci."),
    ("It's very good.", "C'est très bon."),
    ("It's not a tea, it's a coffee.", "Ce n'est pas un thé, c'est un café."),
    ("Two beers, and a jug of water, please.", "Deux bières et une carafe d'eau, s'il vous plaît."),
    ("No, thank you. The bill, please.", "Non, merci. L'addition, s'il vous plaît."),
    ("Thank you, have a good evening.", "Merci, bonne soirée."),
]:
    drill(cue, ans)
pause(0.6)

chapter("Sound: two kinds of u")
H("Today's sound. Where English has one 'oo', French has two different vowels. "
  "The first is easy: lips rounded, tongue back. You know it from 'hello', 'for you' and 'a glass of red wine'. Listen, and copy.")
for w in ["Bonjour.", "Pour vous.", "Un verre de vin rouge."]:
    M(w, repeat=1)
H("The second doesn't exist in English. Say 'ee', keep your tongue exactly there, "
  "and round your lips tight, as if to whistle. It's in 'a table', 'a beer' and 'of course'.")
for w in ["Une table.", "Une bière.", "Bien sûr."]:
    M(w, repeat=2)
H("Both in one sentence: a beer for you.")
M("Une bière pour vous.", speed=0.8, repeat=2)
H("And one more vowel, the one in 'two' and 'euros'. Say 'ay', and round your lips.")
M("Deux euros.", repeat=2)
pause(0.6)

chapter("Shadowing")
H("Now, shadowing: one line at a time. Repeat each line at once, copying the melody.")
shadow(SCENE)
H("Now the scene with your lines left silent. Say your line in the pause, then you'll hear it, to check.")
your_turn(SCENE)
pause(0.6)

chapter("Role-play")
H("Role-play. It's evening. You want a table for two, a glass of wine and a tea. "
  "He'll ask you one question that wasn't in the scene, so listen. Later, he'll check on you, and you ask for the bill. "
  "Answer in the pauses. After each pause you'll hear a model answer.")
ROLEPLAY = [
    ("W", "Bonsoir !"),
    ("M", "Bonsoir. Une table pour deux, s'il vous plaît."),
    ("W", "Bien sûr. Vous désirez ?"),
    ("M", "Un verre de vin et un thé, s'il vous plaît."),
    ("W", "Rouge ou blanc ?"),
    ("M", "Blanc, s'il vous plaît."),
    ("W", "Très bien. Autre chose ?"),
    ("M", "Une carafe d'eau, s'il vous plaît."),
    ("H", "A little later."),
    ("W", "Ça va ? Tout va bien ?"),
    ("M", "Oui, ça va, merci. C'est très bon."),
    ("W", "Autre chose ?"),
    ("M", "Non, merci. L'addition, s'il vous plaît."),
    ("W", "Ça fait onze euros."),
    ("M", "Voilà. Merci, bonne soirée !"),
    ("W", "Merci à vous. Bonne soirée !"),
]
your_turn(ROLEPLAY, other_speed=0.9, model_speed=0.9, slack=1.0)
H("Once more, faster.")
your_turn(ROLEPLAY, other_speed=1.05, model_speed=1.0, slack=0.6)
pause(0.6)

chapter("At natural speed")
H("Now the first scene again, at natural speed. Just listen.")
listen(SCENE, speed=1.05, gap=0.5)
pause(0.6)

chapter("Three sentences of the day")
H("The three sentences of the day. Say each one after me.")
M("Une table pour deux, s'il vous plaît.", repeat=1)
M("Un verre de vin rouge et une carafe d'eau.", repeat=1)
M("L'addition, s'il vous plaît.", repeat=1)
H("That's episode three. Next time: what to do when the answer comes back in fast French and you understand nothing. "
  "It's the most useful episode of the week.")
F("À bientôt !", speed=1.0, after=0.6)

finish(
    summary="An evening on a café terrace: a table for two, wine, beer and the free jug of water, "
            "saying that something is good, and asking for the bill. Plus c'est / ce n'est pas, il y a, "
            "and the two French u sounds.",
    phrases=[
        ("Bonsoir. / Bonne soirée.", "Good evening. / Have a good evening."),
        ("Une table pour deux, s'il vous plaît.", "A table for two, please."),
        ("Vous désirez ?", "What would you like?"),
        ("un verre de vin rouge / blanc", "a glass of red / white wine"),
        ("une bière, un thé, un café crème", "a beer, a tea, a coffee with milk"),
        ("une carafe d'eau", "a jug of tap water (free)"),
        ("Pour moi, un thé.", "For me, a tea."),
        ("Ça va ? Tout va bien ? / Oui, ça va, merci.", "Everything okay? / Yes, fine, thanks."),
        ("C'est très bon.", "It's very good."),
        ("Ce n'est pas un thé, c'est un café.", "It's not a tea, it's a coffee."),
        ("Il y a une table pour deux ?", "Is there a table for two?"),
        ("Autre chose ? / Non, merci.", "Anything else? / No, thank you."),
        ("L'addition, s'il vous plaît.", "The bill, please."),
    ],
)
