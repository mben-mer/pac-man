# Répartition des tâches

## Par fichier

| Fichier | Principalement | Contenu |
|---|---|---|
| `pac-man.py` | mben-mer | Point d'entrée, vérification des arguments |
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
| `Makefile`, `.flake8`, `pyproject.toml` | badekeul | Outils |
| `pacman.spec` | mben-mer | Packaging PyInstaller |

## Tâches partagées

- Tests de bout en bout et correction des bugs trouvés en jouant.
- Packaging final et page itch.io.
- README et dossier de gestion de projet.
- Relecture croisée : chacun doit pouvoir expliquer le code de l'autre à la
  défense.
