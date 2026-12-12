# Planning : prévu et réalisé — contribution de mben-mer

## Estimation initiale (25 octobre)

À partir du sujet, j'ai estimé le projet à **3 à 4 semaines à deux à plein
temps**, ou **5 à 7 semaines à temps partiel** (environ 30 à 40 jours-personne).

Découpage prévu, semaine par semaine :

| Semaine | Objectif prévu |
|---|---|
| 1 | Config parsée, labyrinthe affiché, Pac-Man qui bouge, build PyInstaller de test |
| 2 | Pacgums, score, fantômes qui poursuivent et fuient, vies |
| 3 | Niveaux, timer, pause, highscores |
| 4 | Tous les écrans, saisie du nom, cheat mode |
| 5 | Packaging final, itch.io, robustesse (configs cassées) |
| 6 | README, gestion de projet, relecture croisée, marge |

## Réalisé (ma partie)

| Date | Réalisé |
|---|---|
| 25 oct. | Analyse et traduction du sujet, estimation, analyse du package `mazegenerator` |
| 27 oct. | Environnement (uv, venv), parsing de la config, choix du format de validation, dépôt GitHub et Kanban |
| 29 oct. | Invitation du binôme sur le dépôt et le tableau |
| 6 nov. | BFS d'un fantôme (écrit en moins d'une heure) |
| 11 nov. | Intégration du BFS dans la structure existante, classe abstraite `Ghost`, `Chaser` et `Ambusher` |
| 13 nov. | Correction des cibles invalides (case libre la plus proche) |
| 15 nov. | Collisions basées sur la position à l'écran, `Pincer` |
| 17 nov. | Séparation `Game` / `Level`, chargement des niveaux, nouvelle partie, corrections du parsing, premier build PyInstaller fonctionnel, résolution d'un conflit de merge |
| 28 nov. | Pacgums et super-pacgums, mode mangeable dans `Ghost`, fuite, sortie échelonnée, fantômes en attente inoffensifs, `Patroller`, correction de l'enchaînement des niveaux |

## Écarts entre prévu et réel

- **Le packaging a été testé en semaine 4 au lieu de la semaine 1.** Le risque
  était identifié dès le départ, mais le premier build n'a été fait que le
  17 novembre. Il a révélé un problème de chemins (voir 5.3), corrigé le jour
  même. Le retard n'a pas eu de conséquence, mais le test aurait dû être fait
  plus tôt.
- **Le BFS a pris beaucoup moins de temps que prévu** (moins d'une heure contre
  3 à 4 heures estimées). En revanche, son **intégration** dans le code
  existant a pris plus de temps, à cause des conventions de coordonnées.
- **L'IA des fantômes a été retravaillée plusieurs fois** : le quatrième
  fantôme a d'abord été un `Shy` (timide), puis remplacé par un `Patroller`
  (patrouilleur), parce que son comportement ne me plaisait pas en jeu.
- **La séparation `Game` / `Level` n'était pas prévue** au départ. Elle est
  devenue nécessaire quand il a fallu gérer plusieurs niveaux, et a demandé une
  restructuration du projet (commit « project restructuring »).
