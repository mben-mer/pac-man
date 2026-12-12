# Planning global : prévu et réalisé

## Prévu (estimation du 25 octobre)

3 à 4 semaines à deux à plein temps, ou 5 à 7 semaines à temps partiel.

| Semaine | Objectif | Responsable |
|---|---|---|
| 1 | Config parsée, labyrinthe affiché, Pac-Man qui bouge, build PyInstaller de test | mben-mer (config, build), badekeul (affichage) |
| 2 | Pacgums, score, fantômes qui poursuivent et fuient, vies | mben-mer |
| 3 | Niveaux, timer, pause, highscores | mben-mer (niveaux), badekeul (pause, highscores) |
| 4 | Tous les écrans, saisie du nom, cheat mode | badekeul |
| 5 | Packaging final, itch.io, robustesse (configs cassées) | les deux |
| 6 | README, gestion de projet, relecture croisée, marge | les deux |

## Réalisé (vue d'ensemble)

| Période | mben-mer | badekeul |
|---|---|---|
| 25 oct. – 2 nov. | Analyse du sujet et du package `mazegenerator`, parsing, dépôt et Kanban | Premier commit, prise en main de pygame |
| 3 – 9 nov. | BFS d'un fantôme | Couche de rendu MLX, sprites, mise en page, animation de Pac-Man |
| 10 – 16 nov. | Classe `Ghost`, Chaser, Ambusher, Pincer, collisions | Liste des tâches |
| 17 – 23 nov. | Séparation `Game` / `Level`, chargement des niveaux, premier build | Police bitmap, instructions, highscores, écran de fin |
| 24 – 30 nov. | Pacgums, super-pacgums, mode mangeable, Patroller, points par fantôme | HUD, score, chrono, victoire au dernier niveau |
| 1er – 7 déc. | Accélération des fantômes par niveau, mypy du parsing | Cheat mode, visuels des fantômes, ZQSD, robustesse, lint, Makefile |
| 8 – 14 déc. | Gestion de projet | Hasard des pacgums, niveaux par défaut, gestion de projet |

## Écarts principaux

- **Packaging** : prévu en semaine 1, premier build le 17 novembre, version
  finale (double-clic, highscores, build Linux) pas encore faite.
- **Restructuration `Game` / `Level`** non prévue, nécessaire pour enchaîner
  les niveaux. Elle a déplacé des fichiers et causé un conflit de merge.
- **Rendu sans fonctions pygame interdites** plus long que prévu (police et
  redimensionnement faits à la main).
- **Cheat mode** plus complet que prévu, mais utile pour tester et pour
  l'évaluateur.
- Le code est fonctionnellement complet depuis le 4 décembre ; il reste le
  packaging et la documentation (voir [`reste_a_faire.md`](reste_a_faire.md)).
