# Architecture et points de contact

## Vue d'ensemble

```
pac-man.py ── ConfigParser (config.json)
     │
     └── App  (fenêtre, boucle à 60 images/s)
          └── StateMachine  (écran actif)
               ├── Menus : principal, instructions, highscores, pause, triche, fin
               └── Game  (partie complète)
                    └── Level  (un niveau à la fois)
                         ├── labyrinthe (package mazegenerator)
                         ├── pacgums / super-pacgums (sets de positions)
                         ├── PacMan
                         └── Ghost ×4 : Chaser, Ambusher, Pincer, Patroller
     Partagés : Screen / Image / Fonts (rendu), Highscores, Cheats, Hud
```

## Points de contact entre nos deux parties

| Contact | Qui fournit | Qui utilise | Accord |
|---|---|---|---|
| Config validée (`dico_game`) | mben-mer | `Game`, `Level` | Toutes les clés présentes et valides, niveaux bornés à 14..28 (limite du rendu) |
| `Image`, `Screen` | badekeul | Entités, `Level`, menus | Seul moyen de dessiner, pour respecter la règle MLX |
| `level.gum`, `level.lives`, `level.score`, `time_left()` | mben-mer / badekeul | `Hud` | Lues à chaque image, jamais stockées |
| `Cheats` | badekeul | `Level.update` | État lu à chaque image ; le niveau décide comment l'appliquer |
| Fin de partie | `Game` | Écran de fin | `set_result(gagné, score)` puis changement d'écran |
| `Highscores` | badekeul | Écrans des highscores et de fin, HUD | Un seul objet créé dans `App`, passé par référence |

## Règles suivies par les deux

- Uniquement des fonctions pygame qui ont un équivalent MLX.
- Tout le code dans des classes (pas de fonction au niveau du module).
- Coordonnées `(x, y)` partout, `grid[y][x]` pour la grille.
- Jamais de traceback : message clair et valeur par défaut, ou retour au menu.
- flake8 et mypy propres avant chaque push.
