"""Café Parlé 05: Conversation Lab, Week 1 — everything mixed, faster, and the week check."""
from cafe import *
import cafe

cafe.PRON.update({
    "« No more baguettes ! »": "No more baguette !",
})

start(5, "Le labo : semaine 1", "Conversation Lab, week 1")

H("Episode five: the Conversation Lab. No new material today. We mix everything from this week, speed it up, "
  "and finish with your week one check: can you order, pay and leave, with no English? "
  "Let's warm up. Quick-fire: the pauses are shorter now.")

chapter("Quick-fire")
for cue, ans in [
    ("Hello, I'd like a coffee, please.", "Bonjour, je voudrais un café, s'il vous plaît."),
    ("Do you have croissants?", "Vous avez des croissants ?"),
    ("I'll take two croissants.", "Je prends deux croissants."),
    ("How much is it?", "C'est combien ?"),
    ("That's all, thank you.", "C'est tout, merci."),
    ("To take away.", "À emporter."),
    ("Good evening. A table for two, please.", "Bonsoir. Une table pour deux, s'il vous plaît."),
    ("A glass of white wine and a beer.", "Un verre de vin blanc et une bière."),
    ("A jug of water, please.", "Une carafe d'eau, s'il vous plaît."),
    ("For me, a tea.", "Pour moi, un thé."),
    ("It's very good.", "C'est très bon."),
    ("The bill, please.", "L'addition, s'il vous plaît."),
    ("Sorry, what?", "Pardon ?"),
    ("I don't understand.", "Je ne comprends pas."),
    ("Can you repeat, more slowly, please?", "Vous pouvez répéter, plus lentement, s'il vous plaît ?"),
    ("What does that mean?", "Ça veut dire quoi ?"),
    ("Do you speak English?", "Vous parlez anglais ?"),
    ("I speak a little French.", "Je parle un peu français."),
    ("Thank you very much.", "Merci beaucoup."),
    ("You're welcome.", "De rien."),
    ("I'll pay by card, please.", "Par carte, s'il vous plaît."),
    ("Have a good evening, goodbye.", "Bonne soirée, au revoir."),
]:
    drill(cue, ans, speed=1.0, quick=True)
pause(0.6)

chapter("Numbers and prices")
H("Now, numbers. Count from one to twenty, out loud. Off you go.")
pause(14.0)
M("Un, deux, trois, quatre, cinq.", speed=1.0, after=0.3)
M("Six, sept, huit, neuf, dix.", speed=1.0, after=0.3)
M("Onze, douze, treize, quatorze, quinze.", speed=1.0, after=0.3)
M("Seize, dix-sept, dix-huit, dix-neuf, vingt.", speed=1.0, after=1.0)
H("Prices by ear, at full speed. Say the number in English in the pause.")
for fr, en in [("Ça fait sept euros cinquante.", "Seven fifty."),
               ("Ça fait quatorze euros.", "Fourteen euros."),
               ("Ça fait douze euros dix.", "Twelve ten."),
               ("Ça fait dix-huit euros vingt.", "Eighteen twenty."),
               ("Ça fait neuf euros.", "Nine euros."),
               ("Ça fait dix-sept euros cinquante.", "Seventeen fifty."),
               ("Ça fait onze euros vingt.", "Eleven twenty."),
               ("Ça fait vingt euros.", "Twenty euros.")]:
    hear(fr, en, speed=1.1, think=2.3)
pause(0.6)

chapter("Listening lab")
H("Listening lab. You'll hear three short exchanges at full speed, between a customer and the people serving her. "
  "After each one I'll ask you a question or two. Answer in English, in the pause.")
pause(0.4)
listen([
    ("F", "Bonjour ! Vous désirez ?", 1.1),
    ("M", "Bonjour. Je voudrais deux baguettes et un pain au chocolat, s'il vous plaît.", 1.05),
    ("F", "Très bien. Ça fait quatre euros dix.", 1.1),
    ("M", "Voilà. Merci, bonne journée !", 1.05),
], gap=0.4)
H("What did the customer buy?")
pause(4.5)
H("Two baguettes and a chocolate croissant.")
H("And how much was it?")
pause(3.0)
H("Four euros ten.")
pause(0.5)
H("The second exchange.")
listen([
    ("M", "Bonsoir. Il y a une table pour deux ?", 1.05),
    ("W", "Oui, bien sûr. Vous désirez ?", 1.1),
    ("M", "Pour moi, un verre de vin blanc. Et une bière, s'il vous plaît.", 1.05),
    ("W", "Très bien. Autre chose ?", 1.1),
    ("M", "Non, merci.", 1.05),
], gap=0.4)
H("What did she ask for first?")
pause(3.5)
H("A table for two.")
H("And what did she order?")
pause(4.5)
H("A glass of white wine, and a beer.")
pause(0.5)
H("The third exchange.")
listen([
    ("M", "Bonjour. Un sandwich et un café, s'il vous plaît.", 1.05),
    ("F", "Sur place ou à emporter ?", 1.15),
    ("M", "Pardon ? Vous pouvez répéter ?", 1.05),
    ("F", ["Sur place,", "ou à emporter ?"], 0.9),
    ("M", "Ah, d'accord. À emporter, s'il vous plaît.", 1.05),
    ("F", "Ça fait neuf euros vingt.", 1.1),
    ("M", "Par carte, s'il vous plaît.", 1.05),
], gap=0.4)
H("Is she eating there, or taking it away?")
pause(3.5)
H("Taking it away.")
H("How much was it?")
pause(3.0)
H("Nine euros twenty.")
H("And how did she pay?")
pause(3.0)
H("She paid by card.")
pause(0.6)

chapter("Scene 1: the bakery")
H("Scene one: the bakery, at real speed. You want a baguette and two chocolate croissants. "
  "Answer in the pauses. After each pause you'll hear a model answer.")
your_turn([
    ("F", "Bonjour ! Vous désirez ?", 1.1),
    ("M", "Bonjour. Je voudrais une baguette, s'il vous plaît."),
    ("F", "Une baguette. Et avec ça ?", 1.1),
    ("M", "Je prends deux pains au chocolat."),
    ("F", "Très bien. Autre chose ?", 1.1),
    ("M", "Non, merci, c'est tout. C'est combien ?"),
    ("F", "Ça fait quatre euros.", 1.1),
    ("M", "Voilà."),
    ("F", "Vous voulez un sac ?", 1.1),
    ("M", "Non, merci."),
    ("F", "Merci. Bonne journée !", 1.1),
    ("M", "Merci, bonne journée, au revoir !"),
], model_speed=1.0, slack=0.8)
pause(0.6)

chapter("Scene 2: the terrace")
H("Scene two: the café terrace, in the evening. You want a table for two, then a beer and a glass of red wine. "
  "Later, tell him it's good, and ask for the bill.")
your_turn([
    ("W", "Bonsoir !", 1.05),
    ("M", "Bonsoir. Une table pour deux, s'il vous plaît."),
    ("W", "Bien sûr. Vous désirez ?", 1.05),
    ("M", "Une bière et un verre de vin rouge, s'il vous plaît."),
    ("W", "Très bien. Autre chose ?", 1.05),
    ("M", "Une carafe d'eau, s'il vous plaît."),
    ("H", "A little later."),
    ("W", "Ça va ? Tout va bien ?", 1.05),
    ("M", "Oui, ça va, merci. C'est très bon."),
    ("H", "Now ask for the bill."),
    ("M", "L'addition, s'il vous plaît."),
    ("W", "Ça fait douze euros cinquante.", 1.05),
    ("M", "Par carte, s'il vous plaît."),
    ("W", "Très bien. Merci, bonne soirée !", 1.05),
    ("M", "Merci, bonne soirée, au revoir !"),
], model_speed=1.0, slack=0.8)
pause(0.6)

chapter("Scene 3: something goes wrong")
H("Scene three. Something goes wrong, and he says a sentence you have never heard. Don't panic: use the repair kit. "
  "First ask him to repeat more slowly. If that doesn't help, use the emergency exit. You came in for a baguette.")
your_turn([
    ("F", "Bonjour !", 1.1),
    ("M", "Bonjour. Je voudrais une baguette, s'il vous plaît."),
    ("F", "Ah, désolé, il n'y a plus de baguettes.", 1.15),
    ("M", "Pardon ? Vous pouvez répéter, plus lentement ?"),
    ("F", ["Désolé.", "Il n'y a plus", "de baguettes."], 0.8),
    ("M", "Désolé, je ne comprends pas. Vous parlez anglais ?"),
    ("F", ["Un petit peu.", "« No more baguettes ! »"], 1.0),
    ("M", "Ah, d'accord ! Alors, je prends deux croissants."),
    ("F", "Deux croissants. Ça fait deux euros cinquante.", 1.05),
    ("M", "Voilà. Merci beaucoup !"),
    ("F", "De rien. Bonne journée !", 1.05),
    ("M", "Bonne journée, au revoir !"),
], model_speed=1.0, slack=0.9)
H("That is the whole secret. You didn't understand his sentence, and you still walked out with breakfast, in French.")
pause(0.6)

chapter("The week 1 check")
H("Now the week one check. The task: walk into a café, order two things, ask the price, pay, and leave. "
  "About thirty seconds, with no English. This time there are no model answers after the pauses. "
  "It's just you and him. Are you ready?")
pause(1.2)
CHECK = [
    ("Bonjour !", 5.5, "Bonjour. Je voudrais un café crème, s'il vous plaît."),
    ("Très bien. Et avec ça ?", 4.5, "Un croissant, s'il vous plaît."),
    ("Sur place ou à emporter ?", 3.5, "Sur place."),
    ("C'est tout ?", 5.0, "Oui, c'est tout. C'est combien ?"),
    ("Ça fait six euros vingt.", 3.5, "Voilà."),
    ("Merci. Bonne journée !", 4.5, "Merci, bonne journée, au revoir !"),
]
for line, gap, _ in CHECK:
    F(line, speed=1.05, after=gap)
H("How did it go? Here is one way it could have sounded. Compare it with what you said.")
for line, _, answer in CHECK:
    F(line, speed=1.05, after=0.45)
    M(answer, speed=1.0, after=0.6)
pause(0.4)
H("If you got through it with no English and without freezing, you've passed week one. "
  "If you nearly did, play this episode again tomorrow. "
  "And if it fell apart, that's normal too: replay episodes two to four, then come back.")
pause(0.6)

chapter("Your recording")
H("One last thing. Pause this episode, open the voice recorder on your phone, and record yourself ordering breakfast, "
  "from hello to goodbye. Sixty seconds at most. Keep the recording. In a month you'll play it back, "
  "and you won't believe the difference.")
pause(2.0)
H("That's week one. You can now walk into a bakery or a café in France and get what you want, in French. "
  "Next week: checking into your hotel, and introducing yourself.")
F("Bravo, et à bientôt !", speed=1.0, after=0.6)

finish(
    summary="No new material: the whole week mixed and sped up. Quick-fire review, prices at full speed, "
            "three scenes with surprises, then the Week 1 check: order two things, ask the price, pay and leave, "
            "with no English.",
    phrases=[
        ("The Week 1 check", "Order two things, ask the price, pay and leave. About 30 seconds, no English."),
        ("Passed?", "Move on to Week 2: the hotel, and introducing yourself."),
        ("Nearly?", "Play this episode again tomorrow."),
        ("Not yet?", "Replay episodes 2 to 4, then come back."),
        ("Your recording", "60 seconds on your phone, ordering breakfast from bonjour to au revoir. Keep it."),
        ("Heard, not learned: Il n'y a plus de baguettes.", "There are no baguettes left."),
    ],
)
