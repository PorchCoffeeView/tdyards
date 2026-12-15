"""Print the phonemes espeak-ng gives for French text (the same front end the Piper voices use)."""
import sys
import espeakng_loader
from phonemizer.backend.espeak.wrapper import EspeakWrapper
EspeakWrapper.set_library(espeakng_loader.get_library_path())
EspeakWrapper.set_data_path(espeakng_loader.get_data_path())
from phonemizer.backend import EspeakBackend
from phonemizer.separator import Separator

_backend = None

def ipa(text, lang="fr-fr"):
    global _backend
    if _backend is None:
        _backend = EspeakBackend(lang, preserve_punctuation=True, with_stress=False)
    return _backend.phonemize([text], separator=Separator(phone="", word=" "), strip=True)[0]

if __name__ == "__main__":
    for line in sys.argv[1:]:
        print(f"{line:55} {ipa(line)}")
