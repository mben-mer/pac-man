# Analyse des risques — contribution de badekeul

| Risque | Probabilité | Impact | Mesure prise | État |
|---|---|---|---|---|
| Fonction pygame sans équivalent MLX refusée à l'évaluation | Élevée | Élevé | Vérification de chaque fonction, rendu par copie de pixels, police bitmap | Traité |
| Labyrinthe trop grand pour l'écran | Moyenne | Élevé | Case minimum de 26 px, tailles limitées à 28 dans le parsing, `ValueError` attrapée (retour au menu) | Traité |
| Fichier de highscores absent ou corrompu | Moyenne | Moyen | Fichier absent = liste vide ; JSON invalide = message + liste vide ; entrée invalide ignorée ; échec de sauvegarde = message | Traité |
| Image manquante ou abîmée | Faible | Élevé | `OSError` avec le chemin, message et sortie propre, sans traceback | Traité |
| Points ou vies perdus entre deux niveaux | Moyenne | Moyen | Score et vies recopiés après chaque mise à jour du niveau | Traité |
| Clavier AZERTY à l'évaluation | Élevée | Faible | Flèches + ZQSD, chiffres AZERTY reconnus pour le nom | Traité |
| Jeu packagé qui ne se lance pas par double-clic (pas d'argument) | Élevée | Élevé | Utiliser le `config.json` à côté de l'exécutable quand il n'y a pas d'argument | À faire |
| Highscores perdus dans le jeu packagé (dossier temporaire de PyInstaller) | Élevée | Moyen | Placer le fichier à côté de `sys.executable` | À faire |
| Paquet construit sur Mac alors que l'évaluateur est sur Linux | Élevée | Élevé | Construire aussi sur une machine Linux de l'école, règle `package` dans le Makefile | À faire |
| Devoir expliquer du code écrit avec l'IA | Moyenne | Élevé | Relecture de chaque partie, docstrings partout, réécriture des parties mal comprises | En cours |
