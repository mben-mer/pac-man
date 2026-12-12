# Analyse des risques

| Risque | Probabilité | Impact | Mesure prise | État |
|---|---|---|---|---|
| Fonction pygame sans équivalent MLX refusée à l'évaluation | Élevée | Élevé | Vérification de chaque fonction, rendu par copie de pixels, police bitmap | Traité |
| Package de labyrinthe d'un autre groupe défaillant | Moyenne | Élevé | Analyse complète du package, `try/except`, validation des tailles dans le parsing | Traité |
| Traceback pendant la défense (config modifiée) | Élevée | Élevé | Tests sur une série de configs cassées | Traité |
| Labyrinthe trop grand pour l'écran | Moyenne | Élevé | Case minimum de 26 px, tailles limitées à 28 dans le parsing, `ValueError` attrapée (retour au menu) | Traité |
| Fichier de highscores absent ou corrompu | Moyenne | Moyen | Fichier absent = liste vide ; JSON invalide = message + liste vide ; entrée invalide ignorée ; échec de sauvegarde = message | Traité |
| Image manquante ou abîmée | Faible | Élevé | `OSError` avec le chemin, message et sortie propre, sans traceback | Traité |
| Points ou vies perdus entre deux niveaux | Moyenne | Moyen | Score et vies recopiés après chaque mise à jour du niveau | Traité |
| Clavier AZERTY à l'évaluation | Élevée | Faible | Flèches + WASD + ZQSD, chiffres AZERTY reconnus pour le nom | Traité |
| Jeu trop difficile | Moyenne | Faible | Sortie échelonnée des fantômes, patrouilleur, fantômes en attente inoffensifs, fantômes toujours plus lents que Pac-Man | Traité |
| Conflits Git en travaillant à deux | Élevée | Moyen | Fichiers séparés, `git merge-tree` avant chaque merge, merge plutôt que rebase | Conflits rencontrés et résolus |
| Erreurs mypy accumulées en fin de projet | Moyenne | Moyen | `make lint` avant chaque push | Traité (0 erreur depuis le 1er déc.) |
| Jeu packagé qui ne se lance pas par double-clic | Élevée | Élevé | `config.json` à côté de l'exécutable quand il n'y a pas d'argument | Traité |
| Highscores perdus dans le jeu packagé | Élevée | Moyen | Fichier placé à côté de l'exécutable | Traité |
| Paquet construit sur Mac alors que l'évaluateur est sur Linux | Élevée | Élevé | `make package` sur une machine Linux de l'école | À faire |
| Devoir expliquer du code écrit avec l'IA | Moyenne | Élevé | Relecture de chaque partie, docstrings partout, relecture croisée | En cours |

## Points découverts dans le package `mazegenerator` (mben-mer)

- Le README du package est faux : la taille se donne avec
  `size=(largeur, hauteur)`, pas `width=` / `height=`.
- Les murs sont encodés en bits (nord 1, est 2, sud 4, ouest 8) ; les cases à
  15 forment le motif « 42 » et sont inaccessibles.
- Le package réinitialise le hasard **global** de Python à chaque génération.
- Il plante (`IndexError`) pour une taille nulle ou négative, et renvoie une
  grille fausse pour `(1, 1)`, sans lever d'erreur.
- Il affiche des messages dans le terminal en dessous de 14×10.
