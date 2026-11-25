import pretty_midi
from statistics import mean, median

exemples = [
    ("Bach - Train", "data/maestro/midi/2011/bach_train.midi"),
    ("Liszt - Validation", "data/maestro/midi/2015/liszt_validation.midi"),
    ("Scarlatti - Test", "data/maestro/midi/2008/scarlatti_test.midi")
]

for nom, chemin in exemples:

    midi = pretty_midi.PrettyMIDI(chemin)

    notes = [
        note
        for instrument in midi.instruments
        for note in instrument.notes
    ]

    durees = [note.end - note.start for note in notes]
    pitches = [note.pitch for note in notes]
    velocities = [note.velocity for note in notes]

    # Calcul du nombre maximal de notes simultanées
    evenements = []

    for note in notes:
        evenements.append((note.start, 1))
        evenements.append((note.end, -1))

    # En cas d'égalité, on termine une note avant d'en commencer une autre
    evenements.sort()

    notes_actives = 0
    maximum_simultane = 0

    for temps, variation in evenements:
        notes_actives += variation
        maximum_simultane = max(maximum_simultane, notes_actives)

    print("\n" + "=" * 45)
    print(nom)
    print("=" * 45)

    print("Nombre de notes :", len(notes))

    print(
        "Étendue des notes :",
        pretty_midi.note_number_to_name(min(pitches)),
        "à",
        pretty_midi.note_number_to_name(max(pitches))
    )

    print("Durée moyenne des notes :", round(mean(durees), 3), "s")
    print("Durée médiane des notes :", round(median(durees), 3), "s")

    print(
        "Notes de moins de 0.1 seconde :",
        sum(d < 0.1 for d in durees)
    )

    print("Vélocité moyenne :", round(mean(velocities), 2))

    print("Maximum de notes simultanées :", maximum_simultane)