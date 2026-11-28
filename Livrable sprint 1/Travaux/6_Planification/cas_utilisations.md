# Description détaillée des cas d'utilisation prioritaires

## 1. Générer une représentation audio

| Élément | Description |
|---|---|
| Acteur | Expérimentateur (membre de l'équipe) |
| Objectif | Transformer un signal audio en une représentation exploitable par un modèle de transcription. |
| Priorité | Haute |
| Préconditions | Le fichier audio est disponible et les paramètres de la représentation sont définis. |

### Scénario nominal

1. L'expérimentateur sélectionne un fichier audio.
2. Il choisit la représentation à générer (STFT, Mel, CQT ou MERT).
3. Le système charge et rééchantillonne le signal audio si nécessaire.
4. Le système calcule la représentation avec les paramètres choisis.
5. La représentation obtenue est sauvegardée pour être utilisée par la suite.

### Scénarios alternatifs

- A1 : Le fichier audio est absent ou illisible. Un message d'erreur est affiché.
- A2 : Les paramètres choisis sont invalides. Le système signale l'erreur.
- A3 : La mémoire disponible est insuffisante. Le calcul est interrompu et l'erreur est signalée.

### Postconditions

La représentation audio est générée et disponible pour l'entraînement ou la transcription.

## 2. Configurer une expérience

| Élément | Description |
|---|---|
| Acteur | Expérimentateur (membre de l'équipe) |
| Objectif | Définir les paramètres d'une expérience avant son lancement. |
| Priorité | Haute |
| Préconditions | Les données sont disponibles et les représentations et modèles utilisables sont définis. |

### Scénario nominal

1. L'expérimentateur choisit les données à utiliser.
2. Il choisit la représentation audio (STFT, Mel, CQT ou MERT).
3. Il sélectionne le modèle à utiliser.
4. Il définit les paramètres de la représentation et de l'entraînement si nécessaire.
5. Le système vérifie la validité des paramètres.
6. La configuration est sauvegardée dans un fichier YAML.

### Scénarios alternatifs

- A1 : Un paramètre est manquant ou invalide. Le système demande de le corriger.
- A2 : La représentation choisie est incompatible avec le modèle. Le système signale cette incompatibilité.
- A3 : Les données sélectionnées ne sont pas disponibles. L'expérimentateur doit modifier son choix.

### Postconditions

La configuration est sauvegardée et l'expérience peut être lancée.
La configuration pourra être réutilisée pour reproduire l'expérience.