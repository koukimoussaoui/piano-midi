# Transcription automatique de piano audio vers MIDI

## 1. Présentation du projet

Ce projet s'inscrit dans le cadre du projet de groupe consacré à la transcription automatique de piano audio vers MIDI.

L'objectif général est de développer une approche permettant de retrouver les notes de musique (hauteur, durée et intensité) à partir d'un enregistrement audio de piano.

Mon travail porte principalement sur la préparation et l'exploration des données audio et MIDI du jeu de données MAESTRO.

## 2. Jeu de données MAESTRO

Nous utilisons le jeu de données **MAESTRO v3.0.0** (*MIDI and Audio Edited for Synchronous Tracks and Organization*).

Il contient des enregistrements audio de piano accompagnés de leurs fichiers MIDI correspondants.

L'exploration des métadonnées a donné les résultats suivants :

|     Information         | Résultat              |
|-------------------------|---------:             |
| Nombre total d'extraits | 1 276                 |
| Extraits d'entraînement | 962                   |
| Extraits de validation  | 137                   |
| Extraits de test        | 177                   |
| Durée totale            | Environ 198,65 heures |
| Nombre de compositions  | 856                   |

L'analyse a également permis d'identifier cinq compositions présentes dans plusieurs ensembles.

## 3. Extraits sélectionnés

Trois extraits ont été sélectionnés pour les expérimentations :

| Compositeur | Ensemble   | Fichier audio          |
|-------------|------------|------------------------|
| Bach        | Train      | `bach_train.wav`       |
| Liszt       | Validation | `liszt_validation.wav` |
| Scarlatti   | Test       | `scarlatti_test.wav`   |

Chaque extrait audio possède un fichier MIDI correspondant.

Ces trois exemples permettent de travailler sur des données provenant des trois ensembles du dataset.

## 4. Inspection des fichiers audio et MIDI

Une première analyse a été réalisée afin de vérifier les caractéristiques des fichiers.

Les fichiers audio originaux présentent les caractéristiques suivantes :

- Fréquence d'échantillonnage : 44 100 Hz.
- Nombre de canaux : 2 (stéréo).
- Durées différentes selon les extraits.

Les fichiers MIDI ont également été analysés pour relever :

- Le nombre de notes.
- Les hauteurs des notes.
- Les durées des notes.
- Les vélocités.
- La polyphonie maximale.

### Résultats de l'analyse MIDI

| Extrait   | Nombre de notes | Durée moyenne | Durée médiane | Polyphonie maximale |
|-----------|----------------:|--------------:|--------------:|--------------------:|
| Bach      | 129             | 1,115 s       | 0,781 s       | 7                   |
| Liszt     | 629             | 0,201 s       | 0,096 s       | 9                   |
| Scarlatti | 882             | 0,092 s       | 0,046 s       | 9                   |

Ces résultats montrent que les trois extraits présentent des caractéristiques musicales différentes.

## 5. Vérification de l'alignement audio/MIDI

Une vérification des durées des fichiers audio et MIDI a été effectuée.

| Extrait   | Durée audio | Durée MIDI | Écart   |
|-----------|------------:|-----------:|--------:|
| Bach      | 45,169 s    | 45,169 s   | 0,000 s |
| Liszt     | 46,160 s    | 45,160 s   | 1,005 s |
| Scarlatti | 67,151 s    | 66,217 s   | 1,156 s |

Les durées ne sont donc pas parfaitement identiques pour tous les extraits.

Des visualisations ont également été générées pour observer les informations audio et MIDI.

Les figures sont disponibles dans le dossier `figures/`.

## 6. Rééchantillonnage des fichiers audio

Les fichiers audio originaux sont échantillonnés à 44 100 Hz.

Un rééchantillonnage a été réalisé afin de produire des versions à :

- 16 000 Hz ;
- 24 000 Hz.

Cette étape permet de disposer de fichiers audio avec différentes fréquences d'échantillonnage pour les expérimentations.

Les fichiers rééchantillonnés ont ensuite été vérifiés.

### Résultats à 16 kHz

| Extrait   | Nombre d'échantillons | Durée    |
|-----------|----------------------:|---------:|
| Bach      | 722 710               | 45,169 s |
| Liszt     | 738 567               | 46,160 s |
| Scarlatti | 1 074 414             | 67,151 s |

### Résultats à 24 kHz

| Extrait   | Nombre d'échantillons | Durée    |
|-----------|----------------------:|---------:|
| Bach      | 1 084 065             | 45,169 s |
| Liszt     | 1 107 850             | 46,160 s |
| Scarlatti | 1 611 621             | 67,151 s |

La vérification confirme que les fréquences d'échantillonnage ont bien été modifiées et que les durées des extraits ont été conservées.

## 7. Organisation du projet

```text
piano-midi/
├── data/
│   └── maestro/
│       ├── audio/
│       │   ├── train/
│       │   ├── validation/
│       │   ├── test/
│       │   ├── 16kHz/
│       │   └── 24kHz/
│       ├── midi/
│       ├── metadata/
│       └── maestro-midi.zip
│
├── scripts/
│   ├── info.py
│   ├── inspect_audio_midi.py
│   ├── analyse_midi.py
│   ├── align_check.py
│   ├── visualiser_alignement.py
│   ├── resample.py
│   └── verify_resample.py
│
├── figures/
│   ├── alignement_bach.png
│   ├── alignement_liszt.png
│   └── alignement_scarlatti.png
│
├── rapport/
├── requirements.txt
└── README.md
```

## 8. Description des scripts

| Script                     | Rôle                                               |
|----------------------------|----------------------------------------------------|
| `info.py`                  | Exploration des métadonnées MAESTRO                |
| `inspect_audio_midi.py`    | Inspection des caractéristiques audio et MIDI      |
| `analyse_midi.py`          | Analyse des notes contenues dans les fichiers MIDI |
| `align_check.py`           | Comparaison des durées audio et MIDI               |
| `visualiser_alignement.py` | Génération des figures d'alignement                |
| `resample.py`              | Rééchantillonnage des fichiers audio               |
| `verify_resample.py`       | Vérification des fichiers rééchantillonnés         |

## 9. Installation des dépendances

Le projet utilise Python 3 et les bibliothèques suivantes :

- librosa
- soundfile
- pretty_midi
- matplotlib
- numpy

Pour installer les dépendances :

```bash
pip install -r requirements.txt
```

## 10. Exécution des scripts

Depuis le dossier principal du projet :

```bash
python scripts/info.py
python scripts/inspect_audio_midi.py
python scripts/analyse_midi.py
python scripts/align_check.py
python scripts/visualiser_alignement.py
python scripts/resample.py
python scripts/verify_resample.py
```

## 11. Environnement de travail

- Système d'exploitation : Ubuntu 24.04.
- Version de Python : 3.12.3.
- Environnement virtuel Python : `.venv`.
- Bibliothèques : librosa, soundfile, pretty_midi, matplotlib et numpy.

## 12. Conclusion

Ce travail a permis d'explorer le jeu de données MAESTRO, d'inspecter les fichiers audio et MIDI, d'analyser les caractéristiques des notes et de vérifier les durées des extraits.

Les fichiers audio ont également été rééchantillonnés à 16 kHz et 24 kHz, puis vérifiés.

Les scripts et les figures produits constituent une première étape de préparation des données pour la suite du projet de transcription automatique de piano audio vers MIDI.