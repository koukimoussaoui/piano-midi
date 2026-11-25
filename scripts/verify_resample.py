import soundfile as sf

fichiers = [
    ("16 kHz", "data/maestro/audio/16kHz/"),
    ("24 kHz", "data/maestro/audio/24kHz/")
]

morceaux = [
    "bach_train.wav",
    "liszt_validation.wav",
    "scarlatti_test.wav"
]

for frequence, dossier in fichiers:

    print("\n==============================")
    print("VERSION :", frequence)
    print("==============================")

    for nom in morceaux:

        chemin = dossier + nom

        info = sf.info(chemin)

        print(f"\n{nom}")
        print("Fréquence :", info.samplerate, "Hz")
        print("Canaux :", info.channels)
        print("Échantillons :", info.frames)
        print("Durée :", round(info.duration, 3), "secondes")