"""Café Parlé 04: Pardon ?  (Week 1, Core 4) — the repair kit."""
from cafe import *
import cafe

# what is shown in the transcript  ->  what the voice is given to read
cafe.PRON.update({
    "Ça veut dire quoi, « poulet » ?": "Ça veut dire quoi, poulet ?",
    "Ça veut dire quoi, « sac » ?": "Ça veut dire quoi, sac ?",
    "« Chicken », en anglais.": "Tchikène, en anglais.",   # the baker's English, in a French accent
    "« A bag », en anglais.": "A bag, en anglais.",
})

start(4, "Pardon ?", "Sorry, what? The repair kit")

SCENE = [
    ("F", "Bonjour ! Vous désirez ?", 1.15),
    ("M", "Bonjour. Je voudrais un sandwich, s'il vous plaît."),
    ("F", "Jambon, poulet ou fromage ?", 1.1),
    ("M", "Pardon ?"),
    ("F", "Jambon, poulet ou fromage ?", 1.1),
    ("M", "Désolé, je ne comprends pas. Vous pouvez répéter, plus lentement, s'il vous plaît ?"),
    ("F", ["Bien sûr.", "Jambon,", "poulet,", "ou fromage ?"], 0.8),
    ("M", "Ça veut dire quoi, « poulet » ?"),
    ("F", ["Poulet.", "« Chicken », en anglais."], 0.9),
    ("M", "Ah, d'accord ! Poulet, s'il vous plaît."),
    ("F", "Très bien. Vous parlez bien français !", 1.0),
    ("M", "Merci. Je parle un peu français."),
    ("F", "Ça fait six euros cinquante.", 1.0),
    ("M", "Voilà."),
    ("F", "Merci beaucoup !", 1.0),
    ("M", "De rien. Bonne journée !"),
    ("F", "Bonne journée, au revoir !", 1.0),
]

H("Episode four. Here is the truth about speaking French in France: you'll say your sentence perfectly, "
  "and the answer will come back at full speed. Today you get the repair kit: six short phrases that slow people down, "
  "get things repeated, and keep the conversation in French. First, the warm-up. English from me, French from you.")

chapter("Warm-up")
drill("Good evening. A table for two, please.", "Bonsoir. Une table pour deux, s'il vous plaît.")
drill("A glass of red wine and a beer.", "Un verre de vin rouge et une bière.")
drill("It's very good.", "C'est très bon.")
drill("The bill, please.", "L'addition, s'il vous plaît.")
drill("I'll take two croissants.", "Je prends deux croissants.")
drill("Do you have baguettes?", "Vous avez des baguettes ?")
drill("It's not a tea, it's a coffee.", "Ce n'est pas un thé, c'est un café.")
H("Two prices by ear. Say the number in English in the pause.")
hear("Ça fait dix-neuf euros cinquante.", "Nineteen fifty.")
hear("Ça fait neuf euros.", "Nine euros.")

chapter("The scene")
H("Now the scene. You're buying a sandwich for lunch, and the baker speaks at full speed. "
  "Don't try to understand him. Listen to what the customer does.")
pause(0.5)
listen(SCENE)
pause(0.6)
H("Once more. This time, notice the three questions the customer asks.")
listen(SCENE)
pause(0.8)

chapter("The repair kit")
H("Let's build the kit. Tool number one is a single word, with your voice going up. It means 'sorry, what?'. Now repeat.")
M("Pardon ?", repeat=2)
teach("With your voice going down, the same word means 'sorry', for when you squeeze past someone.", "Pardon.", repeat=1)
H("Tool number two: I don't understand. Start with 'I understand'.")
M("Je comprends.", repeat=1)
teach("Now wrap the verb in the two little words for 'not', the same ones you met last time.", "Je ne comprends pas.")
H("In fast everyday speech, the first of those two words usually disappears. You'll hear it like this. Just listen.")
M("Je comprends pas.", speed=1.05, after=1.4)
teach("Tool number three: can you repeat? Literally 'you can repeat', with your voice going up at the end.",
      "Vous pouvez répéter ?")
teach("Tool number four changes everything: more slowly.", "Plus lentement.")
teach("More slowly, please.", "Plus lentement, s'il vous plaît.")
teach("Three and four together: can you repeat, more slowly, please?",
      "Vous pouvez répéter, plus lentement, s'il vous plaît ?")
teach("Put 'sorry' in front, and you sound polite instead of lost.", "Désolé.")
teach("Sorry, I don't understand.", "Désolé, je ne comprends pas.", repeat=1)
teach("Tool number five: what does that mean? Use it for a single word you didn't catch.", "Ça veut dire quoi ?")
H("Say the phrase, then the word. For example, with the word for chicken.")
M("Ça veut dire quoi, « poulet » ?", repeat=1)
teach("When the answer makes sense, say 'okay'. You'll hear this word fifty times a day in France.", "D'accord.")
teach("Ah, okay!", "Ah, d'accord !", repeat=1)
teach("Tool number six is the emergency exit: do you speak English? Always ask it in French. It's the polite way in.",
      "Vous parlez anglais ?")
teach("To get someone's attention first: excuse me.", "Excusez-moi.")
teach("Excuse me, do you speak English?", "Excusez-moi, vous parlez anglais ?", repeat=1)
teach("When people compliment your French, and they will, you say: I speak a little French. First, 'a little'.", "Un peu.")
teach("I speak a little French.", "Je parle un peu français.")
teach("One more for the kit. If you can point at something but don't know the word: how do you say that in French?",
      "Comment dit-on ça en français ?")
teach("Finally, two polite extras. Thank you very much.", "Merci beaucoup.")
teach("And the reply: you're welcome. Literally, 'it's nothing'.", "De rien.")
pause(0.6)

chapter("Build sentences")
H("Now you build sentences. English from me, French from you, then the answer. Say the answer once more after it.")
for cue, ans in [
    ("Sorry, what?", "Pardon ?"),
    ("I don't understand.", "Je ne comprends pas."),
    ("Can you repeat, please?", "Vous pouvez répéter, s'il vous plaît ?"),
    ("More slowly, please.", "Plus lentement, s'il vous plaît."),
    ("Do you speak English?", "Vous parlez anglais ?"),
    ("I speak a little French.", "Je parle un peu français."),
    ("What does that mean?", "Ça veut dire quoi ?"),
    ("Ah, okay!", "Ah, d'accord !"),
    ("Sorry, I don't understand. Can you repeat?", "Désolé, je ne comprends pas. Vous pouvez répéter ?"),
    ("Excuse me, do you speak English?", "Excusez-moi, vous parlez anglais ?"),
    ("How do you say that in French?", "Comment dit-on ça en français ?"),
    ("Thank you very much.", "Merci beaucoup."),
    ("You're welcome.", "De rien."),
]:
    drill(cue, ans)
pause(0.6)

chapter("The wall of French")
H("Now a different kind of exercise. He will say things, fast, that you have never heard. "
  "Your job is not to understand them. Your job is to react, in French, with the right tool. "
  "First one: ask him what he said, and to repeat it more slowly.")
your_turn([
    ("F", "Vous réglez par carte ou en espèces ?", 1.2),
    ("M", "Pardon ? Vous pouvez répéter, plus lentement ?"),
    ("F", ["Par carte,", "ou en espèces ?"], 0.8),
])
pause(0.4)
H("He's asking how you want to pay: by card, or in cash? The first option, and 'please', is all you need. By card, please.")
M("Par carte, s'il vous plaît.", repeat=2)
H("Second one. This time, catch his last word, and ask what it means.")
your_turn([
    ("F", "Vous voulez un sac ?", 1.15),
    ("M", "Ça veut dire quoi, « sac » ?"),
    ("F", ["Un sac.", "« A bag », en anglais."], 0.9),
    ("H", "It means a bag, and you don't need one. Tell him: no, thank you."),
    ("M", "Non, merci."),
])
pause(0.4)
H("Third one. This time you are completely lost. Say sorry, say you don't understand, and use the emergency exit.")
your_turn([
    ("F", "Il vous faut autre chose avec ceci ?", 1.25),
    ("M", "Désolé, je ne comprends pas. Vous parlez anglais ?"),
    ("F", "Un petit peu !", 1.0),
])
pause(0.4)
H("He said: 'a little bit'. And notice: because you asked in French, you get a smile along with the English.")
pause(0.6)

chapter("Sound: the French r, and silent endings")
H("Today's sound: the French r. It isn't made with the tip of the tongue. It's a soft scrape at the very back of the mouth, "
  "like a gentle gargle. Listen, and copy.")
for w in ["Pardon.", "Merci.", "Répéter.", "Au revoir.", "Français."]:
    M(w, after=1.5)
H("And a rule that makes French easier to say than to read: the last consonant of a word is usually silent. "
  "Listen for what you don't hear.")
M("Je ne comprends pas.", repeat=1)
H("No d, and no s.")
M("Vous parlez français ?", repeat=1)
H("No z at the end of the verb, and no s at the end of 'French'.")
M("Plus lentement.", repeat=1)
H("And no t.")
pause(0.6)

chapter("Shadowing")
H("Now, shadowing: this time, only the customer's lines. Repeat each one at once, copying the melody.")
shadow(SCENE, only=("M",))
H("Now the whole scene with your lines left silent. Say your line in the pause, then you'll hear it, to check.")
your_turn(SCENE)
pause(0.6)

chapter("Role-play")
H("Role-play. You want a cheese sandwich and a coffee, to go. Cheese is the last of his three options. "
  "He speaks fast, so use your kit. At the end, pay by card. "
  "Answer in the pauses. After each pause you'll hear a model answer.")
ROLEPLAY = [
    ("F", "Bonjour ! Vous désirez ?", 1.15),
    ("M", "Bonjour. Je voudrais un sandwich et un café, s'il vous plaît."),
    ("F", "Jambon, poulet ou fromage ?", 1.1),
    ("M", "Pardon ? Vous pouvez répéter, plus lentement ?"),
    ("F", ["Jambon,", "poulet,", "ou fromage ?"], 0.8),
    ("M", "Fromage, s'il vous plaît."),
    ("F", "Sur place ou à emporter ?", 1.15),
    ("M", "À emporter."),
    ("F", "Vous voulez un sac ?", 1.15),
    ("M", "Non, merci."),
    ("F", "Ça fait huit euros.", 1.05),
    ("M", "Par carte, s'il vous plaît."),
    ("F", "Très bien. Merci beaucoup !", 1.0),
    ("M", "De rien. Bonne journée !"),
    ("F", "Bonne journée, au revoir !", 1.0),
]
your_turn(ROLEPLAY, model_speed=0.9, slack=1.0)
H("Once more. Shorter pauses this time.")
your_turn(ROLEPLAY, model_speed=1.0, slack=0.6)
pause(0.6)

chapter("Three sentences of the day")
H("The three sentences of the day. Say each one after me.")
M("Pardon ? Vous pouvez répéter ?", repeat=1)
M("Plus lentement, s'il vous plaît.", repeat=1)
M("Ça veut dire quoi ?", repeat=1)
H("That's episode four. Next time is the Conversation Lab: no new words, everything mixed and faster, "
  "and your week one check.")
F("À bientôt !", speed=1.0, after=0.6)

finish(
    summary="The repair kit: six short phrases for when the answer comes back in fast French. "
            "Get it repeated, get it slower, ask what a word means, and the polite way to ask for English. "
            "Plus the French r and the silent endings.",
    phrases=[
        ("Pardon ?", "Sorry, what?"),
        ("Je ne comprends pas.", "I don't understand."),
        ("Vous pouvez répéter ?", "Can you repeat?"),
        ("Plus lentement, s'il vous plaît.", "More slowly, please."),
        ("Ça veut dire quoi ?", "What does that mean?"),
        ("Vous parlez anglais ?", "Do you speak English?"),
        ("Désolé. / Excusez-moi.", "Sorry. / Excuse me."),
        ("Ah, d'accord !", "Ah, okay!"),
        ("Je parle un peu français.", "I speak a little French."),
        ("Comment dit-on ça en français ?", "How do you say that in French?"),
        ("Merci beaucoup. / De rien.", "Thank you very much. / You're welcome."),
        ("Par carte, s'il vous plaît.", "By card, please."),
        ("Heard, not learned: jambon, poulet, fromage, un sac", "ham, chicken, cheese, a bag"),
    ],
)
