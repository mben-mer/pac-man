# Organisation et outils

## Répartition par domaine

| Domaine | mben-mer | badekeul |
|---|---|---|
| Analyse | Lecture et traduction du sujet, première estimation, identification des risques | |
| Générateur de labyrinthe | Analyse du package A-Maze-ing attribué (`mazegenerator` 2.1.0) | |
| Configuration | Parsing du JSON avec commentaires, validation, valeurs par défaut | Niveaux par défaut progressifs, bornes adaptées au rendu |
| IA des fantômes | BFS, classe abstraite `Ghost`, quatre comportements, fuite, retour au coin | |
| Mécanique de jeu | Collisions, pacgums et super-pacgums, mode mangeable, sortie échelonnée | Accélération par niveau (correction) |
| Partie et niveaux | Séparation `Game` / `Level`, un niveau à la fois, nouvelle partie, enchaînement | Score total, victoire au dernier niveau, chrono du niveau |
| Rendu | | Couche compatible MLX (`Image`, `Screen`), redimensionnement à la main, animation de Pac-Man |
| Mise en page | | Fenêtre 1280×768, labyrinthe centré entre deux panneaux HUD, taille de case calculée |
| Texte | | Police bitmap, `Font` et `Fonts`, polices de couleur |
| Écrans | | Menu principal, pause, instructions, highscores, écran de fin, menu de triche |
| Highscores | | Lecture, validation, tri et sauvegarde du top 10 |
| HUD | | Score, meilleur score, vies, niveau, temps, pacgums restantes, « CHEAT ON » |
| Cheat mode | | Six triches |
| Visuels des fantômes | | Clignotement bleu/blanc, version atténuée pendant l'attente |
| Robustesse | | ZQSD, chargement des images sans plantage |
| Packaging | Point d'entrée `pac-man.py`, premier build PyInstaller, correction des chemins | Lancement par double-clic, highscores à côté de l'exécutable, `make package`, `HOW_TO_PLAY.txt` |
| Outils | Dépôt GitHub | `Makefile`, configuration flake8, dépendances de dev |
| Documentation | Gestion de projet | README (anglais et français), gestion de projet |

## Répartition par fichier

| Fichier | Principalement | Contenu |
|---|---|---|
| `pac-man.py` | mben-mer (badekeul : lancement packagé) | Point d'entrée, vérification des arguments |
| `src/parsing.py` | mben-mer | Lecture et validation de la config |
| `src/game.py` | mben-mer (badekeul : score, victoire) | Partie : enchaînement des niveaux, vies, score total |
| `src/level.py` | mben-mer (badekeul : chrono, triches, mise en page) | Un niveau : labyrinthe, pacgums, contacts |
| `src/entities.py` | les deux | `Entity`, `PacMan`, `Ghost` (déplacement, mode mangeable) |
| `src/ghosts.py` | mben-mer | Chaser, Ambusher, Pincer, Patroller (BFS) |
| `src/render.py` | badekeul | `Image`, `Screen`, `Font` : rendu compatible MLX |
| `src/fonts.py` | badekeul | Polices par rôle |
| `src/menus.py` | badekeul | Menus et écrans |
| `src/hud.py` | badekeul | Panneaux pendant la partie |
| `src/highscores.py` | badekeul | Top 10 |
| `src/cheats.py` | badekeul | État des triches |
| `src/app.py`, `src/state_machine.py` | les deux | Fenêtre, boucle principale, changement d'écran |
| `src/constants.py` | les deux | Fenêtre, mise en page, chemins |
| `Makefile`, `.flake8`, `pyproject.toml` | badekeul | Outils |
| `pacman.spec` | mben-mer | Packaging PyInstaller |
| `HOW_TO_PLAY.txt` | badekeul | Instructions livrées dans le paquet |

Les tâches partagées : tests de bout en bout, correction des bugs trouvés en
jouant, packaging final et itch.io, README, gestion de projet, et relecture
croisée (chacun doit pouvoir expliquer le code de l'autre à la défense).

## Outils

- **Dépôt GitHub** `pac-man`, créé par mben-mer et partagé avec le binôme.
- **Suivi des tâches** : des listes de tâches dans le dépôt (`TO_DO.md` à
  partir du 13 novembre, puis `to_do.txt`), remplacées à la fin par
  [`reste_a_faire.md`](reste_a_faire.md).
- **uv** pour l'environnement virtuel et les dépendances, **Makefile** pour les
  commandes courantes.
- **Vérifications** : `make lint` (flake8 + mypy avec les options du sujet)
  avant chaque push ; depuis le 1er décembre, 0 erreur flake8 et mypy.

## Méthode Git

1. Travail sur `main`, chacun surtout dans ses propres fichiers (le code des
   fantômes isolé dans `src/ghosts.py`, l'interface dans `src/menus.py`,
   `src/hud.py`, `src/render.py`).
2. Commit local avant de récupérer le travail de l'autre.
3. `git fetch`, puis `git merge-tree` pour voir les conflits avant de
   fusionner.
4. `git pull --no-rebase` (merge plutôt que rebase, pour ne pas réécrire
   l'historique partagé).
5. Lancer le jeu et `make lint` après chaque merge.
6. Prévenir l'autre avec la liste des changements, surtout quand on a touché
   à ses fichiers (d'abord dans un fichier `modif.txt`, puis par message).

## Règles communes

- Uniquement des fonctions pygame qui ont un équivalent MLX : chaque nouvelle
  fonction est vérifiée avant d'être utilisée.
- Tout le code dans des classes (pas de fonction au niveau du module).
- Coordonnées `(x, y)` partout, `grid[y][x]` pour la grille.
- Jamais de traceback : message clair et valeur par défaut, ou retour au menu.

## Usage de l'IA

Nous avons tous les deux utilisé un assistant IA (Claude) pour expliquer des
concepts et des erreurs, relire notre code, trouver des bugs, estimer les
charges de travail et discuter des choix.

- **mben-mer** : il a aussi écrit certaines parties à la demande (correction
  des cibles, collisions par position à l'écran, chargement des niveaux,
  réécriture du parsing, mode mangeable dans `Ghost`, `Patroller`).
- **badekeul** : il a aussi écrit certaines parties à la demande (docstrings,
  une partie du HUD et du menu de triche, chargement d'images sans plantage,
  `Makefile`, packaging) et généré par script les sprites `white_ghost.png` et
  `*_dim.png`. Les images de fond (HUD, highscores, écran de fin,
  instructions, cases à cocher, planches de police) ont été faites avec
  Claude Design, sur des coordonnées imposées pour que le code puisse écrire
  dedans.

Chaque partie a été relue et testée, et retravaillée pour pouvoir l'expliquer
et la modifier pendant la défense.
