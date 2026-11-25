import csv

chemin = "data/maestro/metadata/maestro-v3.0.0.csv"

with open(chemin, "r", encoding="utf-8") as fichier:
    lecteur = csv.DictReader(fichier)
    lignes = list(lecteur)

for split in ["train", "validation", "test"]:
    print(f"\n===== {split.upper()} =====")

    # Sélectionner les morceaux de cet ensemble
    morceaux = [
        ligne for ligne in lignes
        if ligne["split"] == split
    ]

    # Trier par durée croissante
    morceaux.sort(key=lambda ligne: float(ligne["duration"]))

    # Afficher les 5 morceaux les plus courts
    for morceau in morceaux[:5]:
        print("\nCompositeur :", morceau["canonical_composer"])
        print("Titre :", morceau["canonical_title"])
        print("Durée :", round(float(morceau["duration"]), 2), "secondes")
        print("Audio :", morceau["audio_filename"])
        print("MIDI :", morceau["midi_filename"])