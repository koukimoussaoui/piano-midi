# ARCHITECTURE.md (version 0)

Projet : transcription automatique de piano, de l'audio au MIDI (Groupe 3). C'est une première version, on la modifiera quand on aura commencé à coder.

## 1. objectif

Dans le projet, on doit comparer plusieurs représentations audio (STFT, mel, CQT et MERT) et plusieurs méthodes (baseline, CNN, CRNN). Pour que ce soit simple, on veut pouvoir changer l'une ou l'autre en modifiant juste un fichier de configuration, sans réécrire le code. Ce document explique comment on découpe le code pour y arriver.

On a deux chaînes. La chaîne expérimentale sert à préparer les données, entraîner les modèles et mesurer les résultats. La chaîne de démonstration sert à transcrire le fichier d'un utilisateur. Les deux utilisent les mêmes modules, comme ça ce qu'on voit dans la démo est exactement ce qu'on a évalué.

![Architecture globale](architecture.png)

## 2. Organisation du dépôt

```
piano-midi/
├── README.md
├── ARCHITECTURE.md
├── requirements.txt
├── configs/            # un fichier YAML par expérience
├── src/pianotrans/
│   ├── types.py        # Note, Features, Activations
│   ├── audio/          # lecture du .wav, rééchantillonnage
│   ├── data/           # MAESTRO : sous-ensemble, découpage, paires (X, Y)
│   ├── features/       # STFT, mel, CQT, MERT
│   ├── models/         # baseline, CNN, CRNN, modèle de référence
│   ├── training/       # entraînement CNN et CRNN
│   ├── postprocessing/ # probabilités -> notes
│   ├── midi_io/        # notes <-> fichier .mid
│   ├── evaluation/     # mir_eval
│   ├── analysis/       # robustesse et analyse des erreurs
│   └── registry.py     # lie un nom du YAML à une classe
├── demo/               # application Streamlit
├── notebooks/          # explorations (MERT, représentations, MAESTRO)
├── scripts/            # prepare, train, evaluate
└── tests/
```

## 3. Rôle de chaque module

| Module | Ce qu'il fait | Entrée | Sortie |
|---|---|---|---|
| audio | lit un .wav, le passe en mono et le rééchantillonne | fichier | signal |
| data | choisit le sous-ensemble de MAESTRO, sépare train / validation / test, vérifie l'alignement audio-MIDI | MAESTRO | paires (X, Y) |
| features | calcule une représentation du son | signal | matrice temps × fréquence |
| models | trouve les notes à partir de la représentation | représentation | notes ou probabilités |
| training | entraîne le CNN et le CRNN | paires (X, Y) | poids du modèle |
| postprocessing | transforme les probabilités en notes avec un début et une fin | probabilités | liste de notes |
| midi_io | écrit et lit les fichiers MIDI | notes | fichier .mid |
| evaluation | compare avec le MIDI de référence (précision, rappel, F1) | notes prédites | scores |
| analysis | teste avec du bruit et classe les erreurs | scores, audio | courbes, tableaux |
| demo | interface pour charger un audio et récupérer le MIDI | fichier .wav | piano-roll, .mid |

Un module n'utilise que ceux qui sont au-dessus de lui dans le tableau. Seuls `demo` et `scripts` assemblent plusieurs modules.