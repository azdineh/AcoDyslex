# 13 December 2026 — Project 9
Drafted English LaTeX protocol, evidence audit, four editorial alternatives, scoring fixtures and a worked parental-guide example. Existing prototype audited; standalone CTC scoring passed controlled no-audio tests, but model integration and empirical evaluation are pending. Existing tests and setup are in results/TECHNICAL_VALIDATION.md. No audio or data use; no active run. HOLD empirical submission until an authorized dataset, paired scores, declarations and author approval are available.

[Qualification du corpus et travaux sans audio](reports/2026-12-13_CORPUS_GATE_AND_PARALLEL_WORK.md) : HOLD pédiatrique. L’analyse suivante avance sur le contrôle d’appariement des erreurs et les vérifications de provenance, sans télécharger de voix ni attendre l’accès aux données.

[Appariement des événements phonémiques](reports/2026-12-13_TYPED_EVENT_SCORING.md) : 7 tests synthétiques réussis. Une alerte au bon mot mais au mauvais endroit ou du mauvais type ne valide pas la caractérisation. L’analyse suivante couvre la séparation des locuteurs et les dénominateurs agrégés, sans données audio.

[Contrôle du partitionnement et des dénominateurs](reports/2026-12-13_SPLIT_AND_PAIRED_COVERAGE_GATE.md) : 7 tests supplémentaires sur métadonnées fictives. Aucun corpus réel qualifié. Suite possible sans audio : relier ces garde-fous à l’agrégation appariée sur données fictives avant tout essai autorisé.

[Évaluation appariée de bout en bout sur cas fictifs](reports/2026-12-13_PAIRED_PIPELINE_DRY_RUN.md) : 4 tests d’intégration réussis, contrôle des partitions et de la couverture avant calcul des métriques et des transitions FP/FN. Suite indépendante : intervalles par locuteur sur groupes fictifs. Aucun corpus réel qualifié.

[Intervalles appariés par locuteur](reports/2026-12-13_SPEAKER_CLUSTER_CHECK.md) : 5 tests synthétiques réussis ; le code signale les cas où un intervalle n’est pas calculable. Les vérifications techniques de cette série sont terminées. La validation empirique et la soumission restent en attente d’un corpus indépendant autorisé et annoté.

[Manuscrit problème–solution, version révisée](manuscript/main.pdf) : article anglais de 7 pages au format Springer, avec exemple de faux négatif caché, analyse acoustique indépendante, validation humaine et guide parental. Sources LaTeX et PDF synchronisés. Les contrôles techniques restent synthétiques ; aucune soumission ni validation empirique.

[Révision à partir du dossier ADC](manuscript/main.pdf) : objectif de détection automatique des erreurs dans la lecture arabe d’enfants déjà diagnostiqués, deux schémas redessinés, 24 références citées et revue du PDF de 10 pages. Les exemples sont illustratifs et les confirmations des adultes restent distinctes de l’évaluation indépendante. Aucun audio ni capture du dossier n’a été publié, aucun résultat pédiatrique ni soumission.


[Sept exemples et livret personnalisé](reports/2026-12-13_ARABIC_CASES_AND_PRACTICE_BOOKLET.md) : [version de relecture](manuscript/main.pdf) de 11 pages, 24 références, trois schémas avec les mots arabes et un exemple détaillé de page du livret. Les sept sorties Whisper sont hypothétiques ; aucun audio ni nouveau résultat empirique. Le PDF est compilé avec XeLaTeX et la classe Springer officielle. La soumission et la validation empirique restent en attente.
