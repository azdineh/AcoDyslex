# Passer de la qualification du corpus au premier essai — 13 décembre 2026

**Décision : HOLD pour une étude sur des enfants ; pas de téléchargement d’audio.** La suite est divisée en tâches indépendantes pour ne pas arrêter le projet à cause du corpus.

## Fil A : données et indépendance
- [AraYoungVoices](https://arxiv.org/html/2610.05044v1), §§3,6 : candidat le plus proche pour la lecture enfantine, audio non destiné à la diffusion. Aucun accès, aucune prise de contact ; ne pas inférer la présence d'une référence phonémique pour tout le corpus.
- [L2-KSU, notice LDC](https://catalog.ldc.upenn.edu/LDC2024S11) : 80 locuteurs, métadonnées de locuteurs dans la version distribuée et lecture en arabe standard ; population et licence ne répondent pas automatiquement au but pédiatrique. Ne pas confondre cette distribution et l'export Hugging Face.
- [IQRA 2026, §§2–3 et tableau 2](https://doi.org/10.21437/Interspeech.2026-2445) et [QuranMB.v2](https://huggingface.co/datasets/IqraEval/QuranMB.v2) : banc de récitation potentiellement utile comme **vérification technique hors domaine**, mais le split public est un test, pas un ensemble de réglage. Documenter la licence, la population, les clés de regroupement et la lignée des checkpoints avant le premier lot. Pas de seuil choisi sur QuranMB.v2. Si ces points ne sont pas vérifiables, ne lancer que des contrôles à blanc.
- **Critère de passage** : audio et consentement autorisés, référence réellement prononcée et non uniquement le texte cible, identifiant locuteur indépendant, population déclarée, absence de réutilisation pour le réglage, et décompte agrégé par type d'erreur. Sans ces preuves, aucun chiffre pédiatrique.

## Fil B : travail sans corpus
- Prochaine tâche exécutable : fixtures d’appariement d’événements phonémiques un-à-un, y compris une transposition, une répétition ambiguë, une variation autorisée et un échec d’alignement. Isoler erreur de référence, erreur d’alignement et erreur du modèle. Vérifier que les taux sur mots du code existant ne deviennent pas des taux par phonème sans opération explicite.
- Ensuite : schéma des sorties agrégées et contrôles anti-fuite locuteur/texte ; comparer l'outil aux résultats exhaustifs sur de petites séquences artificielles, sans allégation de performance sur des voix. Conserver l’annexe guide distincte.
- Garder PDF et article au stade protocole. Aucun changement à l’application ni soumission.

