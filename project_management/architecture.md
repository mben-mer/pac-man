# Architecture and contact points

## Overview

```
pac-man.py ── ConfigParser (config.json)
     │
     └── App  (window, loop at 60 frames/s)
          └── StateMachine  (active screen)
               ├── Menus: main, instructions, highscores, pause, cheats, end
               └── Game  (whole game)
                    └── Level  (one level at a time)
                         ├── maze (mazegenerator package)
                         ├── pac-gums / super pac-gums (sets of positions)
                         ├── PacMan
                         └── Ghost ×4: Chaser, Ambusher, Pincer, Patroller
     Shared: Screen / Image / Fonts (rendering), Highscores, Cheats, Hud
```

## Contact points between our two parts

| Contact | Provided by | Used by | Agreement |
|---|---|---|---|
| Validated config (`dico_game`) | mben-mer | `Game`, `Level` | Every key present and valid, levels bounded to 14..28 (rendering limit) |
| `Image`, `Screen` | badekeul | Entities, `Level`, menus | The only way to draw, to respect the MLX rule |
| `level.gum`, `level.lives`, `level.score`, `time_left()` | mben-mer / badekeul | `Hud` | Read at each frame, never stored |
| `Cheats` | badekeul | `Level.update` | State read at each frame; the level decides how to apply it |
| End of game | `Game` | End screen | `set_result(won, score)`, then screen change |
| `Highscores` | badekeul | Highscores and end screens, HUD | A single object created in `App`, passed by reference |

## Rules followed by both

- Only pygame functions that have an MLX equivalent.
- All the code in classes (no module-level functions).
- `(x, y)` coordinates everywhere, `grid[y][x]` for the grid.
- Never a traceback: a clear message and a default value, or back to the
  menu.
- Clean flake8 and mypy before each push.
