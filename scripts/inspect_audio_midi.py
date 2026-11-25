import soundfile as sf
import pretty_midi

exemples = [
    ("Bach - Train",
     "data/maestro/audio/train/bach_train.wav",
     "data/maestro/midi/2011/bach_train.midi"),

    ("Liszt - Validation",
     "data/maestro/audio/validation/liszt_validation.wav",
     "data/maestro/midi/2015/liszt_validation.midi"),

    ("Scarlatti - Test",
     "data/maestro/audio/test/scarlatti_test.wav",
     "data/maestro/midi/2008/scarlatti_test.midi"),
]

for nom, audio_path, midi_path in exemples:
    print("\n" + "=" * 50)
    print(nom)
    print("=" * 50)

    # Informations sur l'audio
    audio = sf.info(audio_path)

    print("\nAUDIO :")
    print("Fréquence d'échantillonnage :", audio.samplerate, "Hz")
    print("Nombre de canaux :", audio.channels)
    print("Nombre de frames :", audio.frames)
    print("Durée :", round(audio.duration, 3), "secondes")

    # Informations sur le MIDI
    midi = pretty_midi.PrettyMIDI(midi_path)

    notes = [
        note
        for instrument in midi.instruments
        for note in instrument.notes
    ]

    print("\nMIDI :")
    print("Nombre d'instruments :", len(midi.instruments))
    print("Nombre total de notes :", len(notes))
    print("Durée MIDI :", round(midi.get_end_time(), 3), "secondes")

    if notes:
        print("Première note :", round(min(n.start for n in notes), 3), "s")
        print("Dernière note terminée :", round(max(n.end for n in notes), 3), "s")


for nom, audio_path, midi_path in exemples:

    midi = pretty_midi.PrettyMIDI(midi_path)

    notes = [
        note
        for instrument in midi.instruments
        for note in instrument.notes
    ]

    notes.sort(key=lambda n: n.start)

    print("\n", nom)
    print("Premières notes :")

    for note in notes[:5]:
        print(
            "Pitch :", note.pitch,
            "| Début :", round(note.start, 3),
            "| Fin :", round(note.end, 3),
            "| Vélocité :", note.velocity
        )

    print("\nDernières notes :")

    for note in notes[-5:]:
        print(
            "Pitch :", note.pitch,
            "| Début :", round(note.start, 3),
            "| Fin :", round(note.end, 3),
            "| Vélocité :", note.velocity
        )