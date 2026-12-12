# Organisation et outils — contribution de badekeul

## Périmètre de ma contribution

| Domaine | Ce que j'ai pris en charge |
|---|---|
| Rendu | Couche de rendu compatible MLX (`src/render.py` : `Image`, `Screen`), redimensionnement des sprites fait à la main, animation de Pac-Man |
| Mise en page | Fenêtre fixe 1280×768, labyrinthe centré entre deux panneaux HUD, taille de case calculée selon le labyrinthe |
| Texte | Police bitmap (planche PNG), classes `Font` et `Fonts`, polices de couleur |
| Écrans | Menu principal, pause, instructions, highscores, écran de fin avec saisie du nom, menu de triche (`src/menus.py`) |
| Highscores | Lecture, validation, tri et sauvegarde du top 10 (`src/highscores.py`) |
| HUD | Panneaux gauche et droit pendant la partie : score, meilleur score, vies, niveau, temps, pacgums restantes, « CHEAT ON » (`src/hud.py`) |
| Score et temps | Score conservé d'un niveau à l'autre, chrono du niveau, condition de victoire |
| Cheat mode | Six triches : invincible, fantômes figés, vitesse, temps infini, vie en plus, niveau suivant (`src/cheats.py`) |
| Visuels des fantômes | Clignotement bleu/blanc en mode mangeable, version atténuée pendant l'attente |
| Robustesse | Contrôles ZQSD, chargement des images sans plantage, retour au menu en cas d'erreur |
| Outils | `Makefile` (install, run, lint, lint-strict, clean), configuration flake8, dépendances de dev avec uv |

## Organisation et outils

- **Dépôt GitHub** `pac-man` partagé avec mon binôme, branche `main`.
- **Méthode de synchronisation** : commit local, `git fetch`, vérification des
  conflits avec `git merge-tree`, puis `git pull --no-rebase`. Les commits de
  merge visibles dans l'historique viennent de là.
- **Communication des changements** : à chaque push, une liste de mes
  modifications pour mon binôme (d'abord dans un fichier `modif.txt`, puis
  directement par message), surtout quand je touchais à ses fichiers.
- **Suivi des tâches** : tableau Kanban du dépôt, plus un fichier `to_do.txt`
  pour ce qui reste avant le rendu (packaging, README, gestion de projet).
- **Vérifications** : `make lint` (flake8 + mypy) avant chaque push ; depuis le
  1er décembre, 0 erreur flake8 et mypy sans erreur.
- **Contrainte suivie en permanence** : le sujet n'autorise pygame que pour les
  fonctions qui ont un équivalent dans la MiniLibX. Avant chaque fonction
  pygame, je vérifiais qu'elle correspondait à une primitive MLX.
- **Usage de l'IA** : j'ai utilisé un assistant IA (Claude) surtout pour
  m'expliquer des concepts, relire mon code, trouver des bugs et discuter des
  choix. Il a aussi écrit certaines parties à ma demande (docstrings, une partie
  du HUD et du menu de triche, le chargement d'images sans plantage, le
  `Makefile`) et généré par script les sprites `white_ghost.png` et `*_dim.png`.
  Les images de fond (HUD, highscores, écran de fin, instructions, cases à
  cocher, planches de police) ont été faites avec Claude Design, sur des
  coordonnées que j'imposais pour que le code puisse écrire dedans. J'ai relu
  et testé chaque partie pour pouvoir l'expliquer et la modifier pendant la
  défense.
