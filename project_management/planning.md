# Planning : prévu et réalisé

## Estimation initiale (25 octobre, mben-mer)

À partir du sujet, le projet a été estimé à **3 à 4 semaines à deux à plein
temps**, ou **5 à 7 semaines à temps partiel** (environ 30 à 40
jours-personne).

## Planning prévu

| Semaine | Objectif | Responsable |
|---|---|---|
| 1 | Config parsée, labyrinthe affiché, Pac-Man qui bouge, build PyInstaller de test | mben-mer (config, build), badekeul (affichage) |
| 2 | Pacgums, score, fantômes qui poursuivent et fuient, vies | mben-mer |
| 3 | Niveaux, timer, pause, highscores | mben-mer (niveaux), badekeul (pause, highscores) |
| 4 | Tous les écrans, saisie du nom, cheat mode | badekeul |
| 5 | Packaging final, itch.io, robustesse (configs cassées) | les deux |
| 6 | README, gestion de projet, relecture croisée, marge | les deux |

## Réalisé

| Date | mben-mer | badekeul |
|---|---|---|
| 25 oct. | Analyse et traduction du sujet, estimation, analyse du package `mazegenerator` | |
| 27 oct. | Environnement (uv, venv), parsing de la config, choix du format de validation, dépôt GitHub | |
| 29 oct. | Invitation du binôme sur le dépôt | Premier commit : fenêtre et premiers tests pygame |
| 6 nov. | BFS d'un fantôme (écrit en moins d'une heure) | |
| 8 nov. | | Couche de rendu « façon MLX » (`Image`, `Screen`), affichage des sprites, mise en page avec HUD latéral, animation de Pac-Man, version de Python pour uv |
| 11 nov. | Intégration du BFS, classe abstraite `Ghost`, `Chaser` et `Ambusher` | |
| 13 nov. | Correction des cibles invalides (case libre la plus proche) | Liste des tâches (`TO_DO.md`) |
| 15 nov. | Collisions basées sur la position à l'écran, `Pincer` | |
| 17 nov. | Séparation `Game` / `Level`, chargement des niveaux, nouvelle partie, corrections du parsing, premier build PyInstaller, résolution d'un conflit de merge | |
| 18 nov. | | Écran d'instructions, police bitmap (planche de caractères) |
| 22 nov. | | Highscores (fichier, validation, top 10), écran des highscores, écran de fin avec saisie du nom, polices de couleur |
| 27 nov. | | Panneaux HUD pendant la partie, suppression du bandeau d'aide des menus |
| 28 – 30 nov. | Pacgums et super-pacgums, mode mangeable dans `Ghost`, fuite, sortie échelonnée, fantômes en attente inoffensifs, `Patroller` (remplace `Shy`), points par fantôme, correction de l'enchaînement des niveaux | Score et chrono du niveau, valeurs du HUD, correction de la victoire au dernier niveau |
| 1er – 2 déc. | Accélération des fantômes par niveau, erreur mypy du parsing | Menu de triche (6 options), Échap pour reprendre, vies en « xN », sprites clignotants des fantômes, flake8 et mypy propres, docstrings, ZQSD, chargement d'images sans plantage, nouvel écran d'instructions |
| 4 déc. | | `Makefile`, vitesse des fantômes par niveau corrigée, config nettoyée, bannière pygame masquée |
| 12 déc. | Gestion de projet | Hasard des pacgums, niveaux par défaut progressifs, README (anglais et français), packaging (double-clic, highscores conservés, `make package`, `HOW_TO_PLAY.txt`), gestion de projet |

## Écarts entre prévu et réel

- **Packaging** : le risque était identifié dès le départ, mais le premier
  build n'a été fait que le 17 novembre (semaine 4 au lieu de 1). Il a révélé
  un problème de chemins, corrigé le jour même. La version finale
  (double-clic, highscores conservés, instructions, `make package`) n'a été
  faite que le 12 décembre. Le build Linux et la page itch.io restent à faire.
- **Le BFS a pris beaucoup moins de temps que prévu** (moins d'une heure
  contre 3 à 4 heures estimées). Son **intégration** dans le code existant a
  pris plus de temps, à cause des conventions de coordonnées.
- **L'IA des fantômes a été retravaillée plusieurs fois** : le quatrième
  fantôme a d'abord été un `Shy` (timide), puis remplacé par un `Patroller`
  (patrouilleur), parce que son comportement ne plaisait pas en jeu.
- **La séparation `Game` / `Level` n'était pas prévue.** Elle est devenue
  nécessaire pour gérer plusieurs niveaux, et a demandé une restructuration du
  projet qui a causé un conflit de merge.
- **Le rendu a pris plus de temps que prévu.** La règle d'équivalence MLX
  interdit `pygame.transform` et `pygame.font` : il a fallu écrire le
  redimensionnement des sprites et une police bitmap. La mise en page a aussi
  été refaite une fois (un agrandissement par facteur entier faisait passer un
  labyrinthe de 728 à 390 px entre 14×14 et 15×15).
- **Le HUD est arrivé en semaine 5 au lieu de la semaine 4**, parce qu'il
  dépendait du score et du chrono.
- **Le cheat mode n'était pas détaillé au départ.** Il est devenu un menu à
  six options, utile aussi pour tester vite et pour l'évaluateur.
- Le code est fonctionnellement complet depuis le 4 décembre.
