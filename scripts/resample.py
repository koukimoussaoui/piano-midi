import os
import librosa
import soundfile as sf

# Les trois fichiers audio
exemples = [
    ("train", "bach_train.wav"),
    ("validation", "liszt_validation.wav"),
    ("test", "scarlatti_test.wav")
]

# Les deux fréquences souhaitées
frequences = [16000, 24000]

for split, nom in exemples:

    # Chemin du fichier original
    chemin_original = f"data/maestro/audio/{split}/{nom}"

    # Chargement de l'audio
    audio, sr_original = sf.read(
        chemin_original,
        dtype="float32",
        always_2d=True
    )

    print(f"\nTraitement de {nom}")
    print("Fréquence originale :", sr_original)

    for frequence in frequences:

        # Rééchantillonnage
        audio_converti = librosa.resample(
            audio,
            orig_sr=sr_original,
            target_sr=frequence,
            axis=0
        )

        # Dossier de destination
        dossier = f"data/maestro/audio/{frequence // 1000}kHz"

        os.makedirs(dossier, exist_ok=True)

        # Enregistrement
        chemin_sortie = os.path.join(dossier, nom)

        sf.write(
            chemin_sortie,
            audio_converti,
            frequence
        )

        print(
            f"Fichier créé : {chemin_sortie} "
            f"({frequence} Hz)"
        )

print("\nRééchantillonnage terminé !")