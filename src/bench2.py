"""Pick the model voice for the learner's lines: phrases (not isolated words), three voices, two recognisers."""
import sys, time, numpy as np, sherpa_onnx
from hearing import judge
V = "/home/claude/voices"
def tts(folder, model):
    d = f"{V}/{folder}"
    return sherpa_onnx.OfflineTts(sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(
        vits=sherpa_onnx.OfflineTtsVitsModelConfig(model=f"{d}/{model}.onnx", lexicon="", data_dir=f"{d}/espeak-ng-data", tokens=f"{d}/tokens.txt"),
        provider="cpu", num_threads=2), max_num_sentences=1))
upmc = tts("vits-piper-fr_FR-upmc-medium", "fr_FR-upmc-medium")
voices = {"tom": (tts("vits-piper-fr_FR-tom-medium", "fr_FR-tom-medium"), 0),
          "siwis": (tts("vits-piper-fr_FR-siwis-medium", "fr_FR-siwis-medium"), 0),
          "pierre": (upmc, 1)}
S = ["Un, deux, trois.", "Quatre, cinq, six.", "Sept, huit, neuf, dix.", "Onze, douze, treize.", "Quatorze, quinze, seize.",
     "Dix-sept, dix-huit, dix-neuf, vingt.", "Douze euros.", "Quinze euros.", "Seize euros.", "Vingt euros.", "Onze euros.",
     "Un café et un croissant.", "Il y a une table pour deux ?", "Il y a.", "Pour moi, un café crème.", "Ah, d'accord !",
     "D'accord.", "Un peu.", "Je parle un peu français.", "Ça veut dire quoi ?", "Vous pouvez répéter ?", "Plus lentement, s'il vous plaît.",
     "Je ne comprends pas.", "Pardon ?", "Désolé.", "Un thé, s'il vous plaît.", "Bonne journée, au revoir !", "Bonne soirée.",
     "Une bière.", "À emporter.", "Je voudrais.", "Je prends.", "Alors.", "Voilà.", "Non, merci.", "Excusez-moi.",
     "Vous parlez anglais ?", "Comment dit-on ça en français ?", "Merci beaucoup.", "De rien.", "C'est très bon.", "L'addition.",
     "Un verre de vin blanc.", "Rouge ou blanc ?", "Une carafe d'eau.", "Vous avez.", "Bonsoir.", "Un pain au chocolat."]
# is synthesis random from call to call?
e, sid = voices["tom"]
a1 = np.asarray(e.generate("Bonne journée.", sid=sid, speed=0.85).samples); a2 = np.asarray(e.generate("Bonne journée.", sid=sid, speed=0.85).samples)
print("two takes identical:", len(a1) == len(a2) and bool(np.allclose(a1, a2)), len(a1), len(a2))
for name, (engine, sid) in voices.items():
    bad = []
    for speed in (0.85, 1.0):
        for s in S:
            a = engine.generate(s, sid=sid, speed=speed)
            ok, err, heard = judge(s, a.samples, a.sample_rate)
            if not ok: bad.append(f"   x{speed} {s!r} -> {heard}")
    print(f"{name:7} {len(bad):2d} of {2*len(S)} not verified"); print("\n".join(bad)); sys.stdout.flush()
