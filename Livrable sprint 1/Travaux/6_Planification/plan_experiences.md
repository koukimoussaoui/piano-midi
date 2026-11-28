# Plan d'expériences progressif

## 1. Objectif

Le but est de comparer les différentes représentations audio (STFT, Mel, CQT et MERT) ainsi que les différents modèles pour voir lesquels donnent les meilleurs résultats de transcription.

On va réaliser les expériences progressivement, en essayant de ne changer qu'un seul paramètre à la fois pour comprendre son impact sur les résultats.

## 2. Protocole expérimental commun

Pour pouvoir comparer les résultats des différentes expériences, on garde autant que possible les mêmes conditions :

- Utilisation du dataset MAESTRO.
- Même répartition des données (train, validation et test).
- Fréquence d'échantillonnage de 16 kHz pour la STFT, le Mel, la CQT et MERT.
- Pas temporel de 32 ms pour les spectrogrammes. Celui de MERT dépend de la version utilisée.
- Mêmes métriques d'évaluation (précision, rappel et F1-score).
- Mêmes paramètres d'entraînement lorsque cela est possible.
- Réglage des paramètres sur les données de validation uniquement.

Les représentations audio devront être alignées temporellement avec les piano-rolls associés avant l'entraînement.

## 3. Modèles de référence

### 3.1. Modèle pré-entraîné

On utilisera le modèle pré-entraîné de Kong et al. (2021).

Un premier test a déjà été réalisé sur un extrait de 30 secondes de MAESTRO.

| Métrique | F1-score |
|---|---|
| Onsets | 0,962 |
| Notes | 0,959 |
| Notes avec offsets | 0,754 |

Ce modèle servira de point de comparaison pour les modèles que nous allons développer par la suite. 
Il sera évalué sur les mêmes données de test que les autres modèles.

### 3.2. Baseline DSP

On mettra également en place une méthode basée sur le traitement du signal (DSP), sans apprentissage automatique.

Cette méthode permettra d'obtenir des résultats de référence avec une approche plus simple et de voir ce que les réseaux de neurones apportent à la transcription.

## 4. Comparaison des représentations audio

On va commencer par comparer les trois représentations classiques en utilisant la même architecture CNN.

| Expérience | Représentation | Modèle |
|---|---|---|
| E1 | STFT | CNN |
| E2 | Mel | CNN |
| E3 | CQT | CNN |

On garde les mêmes conditions d'entraînement pour les trois expériences afin de voir l'influence de la représentation audio sur les résultats de transcription.

On comparera également le temps de calcul et la mémoire nécessaire.

La représentation donnant le meilleur compromis entre les scores sur les données de validation et le coût de calcul sera retenue pour la suite des expériences.

## 5. Comparaison des architectures CNN et CRNN

Après avoir comparé les représentations audio, on garde la représentation retenue pour comparer les deux architectures.

| Expérience | Représentation | Modèle |
|---|---|---|
| E4 | Représentation retenue | CNN |
| E5 | Représentation retenue | CRNN |

Le but est de voir si la prise en compte de l'évolution du signal dans le temps par le CRNN permet d'améliorer la détection des notes, de leurs débuts et de leurs fins.

On comparera les scores obtenus ainsi que le temps d'entraînement et de transcription.

## 6. Expérimentation avec MERT

On utilisera ensuite les représentations extraites du modèle pré-entraîné MERT-v0, adapté à une fréquence d'échantillonnage de 16 kHz.

Dans un premier temps, MERT sera gelé, c'est-à-dire que ses poids ne seront pas modifiés pendant l'entraînement. On entraînera uniquement le réseau chargé de prédire les notes à partir des vecteurs extraits par MERT.

On comparera les résultats obtenus avec ceux des représentations classiques, en gardant une architecture de prédiction aussi similaire que possible.

Il faudra également prendre en compte la différence de pas temporel et vérifier l'alignement avec les notes MIDI.

On comparera les scores, le temps de calcul et l'espace de stockage nécessaire.

## 7. Expériences complémentaires

Si le temps et les ressources disponibles le permettent, on pourra réaliser d'autres expériences :

- Tester différentes couches de MERT pour voir laquelle est la plus adaptée à la transcription du piano.
- Faire du fine-tuning sur MERT pour l'adapter à notre tâche.
- Tester une architecture basée sur les Transformers.
- Tester la robustesse des modèles en ajoutant du bruit aux fichiers audio.

Ces expériences ne sont pas prioritaires et seront réalisées en fonction de l'avancement du projet.

## 8. Ordre de réalisation et priorités

| Étape | Travail à réaliser | Priorité |
|---|---|---|
| 1 | Préparer les données et vérifier leur alignement | Haute |
| 2 | Évaluer le modèle pré-entraîné et mettre en place la baseline DSP  | Haute |
| 3 | Comparer la STFT, le Mel et la CQT avec un CNN | Haute |
| 4 | Comparer le CNN et le CRNN | Haute |
| 5 | Tester MERT gelé | Haute |
| 6 | Comparer et analyser les résultats obtenus | Haute |
| 7 | Réaliser les expériences complémentaires | Faible |

On commence par les méthodes les plus simples avant de passer aux modèles plus complexes.

Les expériences complémentaires seront réalisées en fonction du temps et des ressources disponibles.
