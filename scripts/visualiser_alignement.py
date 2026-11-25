import soundfile as sf
import pretty_midi
import matplotlib.pyplot as plt
import numpy as np

exemples = [
    ("Bach", "data/maestro/audio/train/bach_train.wav",
     "data/maestro/midi/2011/bach_train.midi"),

    ("Liszt", "data/maestro/audio/validation/liszt_validation.wav",
     "data/maestro/midi/2015/liszt_validation.midi"),

    ("Scarlatti", "data/maestro/audio/test/scarlatti_test.wav",
     "data/maestro/midi/2008/scarlatti_test.midi")
]

for nom, audio_path, midi_path in exemples:

    # Charger l'audio
    audio, sr = sf.read(audio_path)

    # Convertir en mono pour la visualisation
    if audio.ndim == 2:
        audio = np.mean(audio, axis=1)

    temps = np.arange(len(audio)) / sr

    # Charger le MIDI
    midi = pretty_midi.PrettyMIDI(midi_path)

    fig, axes = plt.subplots(2, 1, figsize=(14, 8))

    # Graphique 1 : signal audio
    axes[0].plot(temps, audio)
    axes[0].set_title(f"{nom} - Signal audio")
    axes[0].set_ylabel("Amplitude")
    axes[0].set_xlabel("Temps (secondes)")
    axes[0].grid()

    # Graphique 2 : notes MIDI
    for instrument in midi.instruments:

        for note in instrument.notes:

            axes[1].barh(
                note.pitch,
                note.end - note.start,
                left=note.start,
                height=0.6
            )

    axes[1].set_title(f"{nom} - Piano-roll MIDI")
    axes[1].set_ylabel("Hauteur (MIDI pitch)")
    axes[1].set_xlabel("Temps (secondes)")
    axes[1].grid()

    plt.tight_layout()

    nom_fichier = f"alignement_{nom.lower()}.png"
    plt.savefig(nom_fichier, dpi=150)

    print(f"Graphique créé : {nom_fichier}")

    plt.close()