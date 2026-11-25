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
     "data/maestro/midi/2008/scarlatti_test.midi")
]

for nom, audio_path, midi_path in exemples:

    print("\n" + "=" * 45)
    print(nom)
    print("=" * 45)

    # Informations audio
    audio_info = sf.info(audio_path)
    duree_audio = audio_info.duration

    # Informations MIDI
    midi = pretty_midi.PrettyMIDI(midi_path)

    notes = []

    for instrument in midi.instruments:
        notes.extend(instrument.notes)

    premiere_note = min(
        note.start for note in notes
    )

    derniere_note = max(
        note.end for note in notes
    )

    # Comparaison
    difference = duree_audio - derniere_note

    print(f"Durée audio : {duree_audio:.3f} s")
    print(f"Durée MIDI : {midi.get_end_time():.3f} s")
    print(f"Nombre de notes : {len(notes)}")
    print(f"Première note : {premiere_note:.3f} s")
    print(f"Dernière note : {derniere_note:.3f} s")
    print(f"Différence audio/MIDI : {difference:.3f} s")