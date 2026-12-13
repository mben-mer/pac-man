# Organization and tools

## Split by domain

| Domain | mben-mer | badekeul |
|---|---|---|
| Analysis | Reading and translating the subject, first estimate, identifying risks | |
| Maze generator | Analysis of the assigned A-Maze-ing package (`mazegenerator` 2.1.0) | |
| Configuration | Parsing JSON with comments, validation, default values | Progressive default levels, bounds matching the rendering |
| Ghost AI | BFS, abstract `Ghost` class, four behaviours, fleeing, going back to the corner | |
| Game mechanics | Collisions, pac-gums and super pac-gums, edible mode, staggered release | Speed-up per level (fix) |
| Game and levels | `Game` / `Level` split, one level at a time, new game, level sequence | Total score, win at the last level, level timer |
| Rendering | | MLX-compatible layer (`Image`, `Screen`), resizing by hand, Pac-Man animation |
| Layout | | 1280×768 window, maze centred between two HUD panels, computed cell size |
| Text | | Bitmap font, `Font` and `Fonts`, coloured fonts |
| Screens | | Main menu, pause, instructions, highscores, end screen, cheat menu |
| Highscores | | Reading, validating, sorting and saving the top 10 |
| HUD | | Score, best score, lives, level, time, pac-gums left, "CHEAT ON" |
| Cheat mode | | Six cheats |
| Ghost visuals | | Blue/white blinking, dimmed version while waiting |
| Robustness | | ZQSD, crash-safe image loading |
| Packaging | `pac-man.py` entry point, first PyInstaller build, path fix | Double-click launch, highscores next to the executable, `make package`, `HOW_TO_PLAY.txt` |
| Tools | GitHub repository | `Makefile`, flake8 configuration, dev dependencies |
| Documentation | Project management | README (English and French), project management, English docstrings |

## Split by file

| File | Mainly | Content |
|---|---|---|
| `pac-man.py` | mben-mer (badekeul: packaged launch) | Entry point, argument check |
| `src/parsing.py` | mben-mer | Reading and validating the config |
| `src/game.py` | mben-mer (badekeul: score, win) | Game: level sequence, lives, total score |
| `src/level.py` | mben-mer (badekeul: timer, cheats, layout) | One level: maze, pac-gums, contacts |
| `src/entities.py` | both | `Entity`, `PacMan`, `Ghost` (movement, edible mode) |
| `src/ghosts.py` | mben-mer | Chaser, Ambusher, Pincer, Patroller (BFS) |
| `src/render.py` | badekeul | `Image`, `Screen`, `Font`: MLX-compatible rendering |
| `src/fonts.py` | badekeul | Fonts by role |
| `src/menus.py` | badekeul | Menus and screens |
| `src/hud.py` | badekeul | In-game panels |
| `src/highscores.py` | badekeul | Top 10 |
| `src/cheats.py` | badekeul | Cheat state |
| `src/app.py`, `src/state_machine.py` | both | Window, main loop, screen changes |
| `src/constants.py` | both | Window, layout, paths |
| `Makefile`, `.flake8`, `pyproject.toml` | badekeul | Tools |
| `pacman.spec` | mben-mer | PyInstaller packaging |
| `HOW_TO_PLAY.txt` | badekeul | Instructions shipped in the package |

Shared tasks: end-to-end tests, fixing bugs found while playing, final
packaging and itch.io, README, project management, and cross-review (each
member must be able to explain the other's code at the defense).

## Tools

- **GitHub repository** `pac-man`, created by mben-mer and shared with the
  teammate.
- **Task tracking**: task lists in the repository (`TO_DO.md` from
  13 November, then `to_do.txt`), replaced at the end by
  [`remaining_work.md`](remaining_work.md).
- **uv** for the virtual environment and the dependencies, **Makefile** for
  the usual commands.
- **Checks**: `make lint` (flake8 + mypy with the subject's flags) before each
  push; since 1 December, 0 flake8 and mypy errors.

## Git method

1. Work on `main`, each member mostly in their own files (ghost code isolated
   in `src/ghosts.py`, interface in `src/menus.py`, `src/hud.py`,
   `src/render.py`).
2. Commit locally before getting the other's work.
3. `git fetch`, then `git merge-tree` to see the conflicts before merging.
4. `git pull --no-rebase` (merge rather than rebase, so as not to rewrite the
   shared history).
5. Run the game and `make lint` after each merge.
6. Tell the other member the list of changes, especially after touching their
   files (first in a `modif.txt` file, then by message).

## Shared rules

- Only pygame functions that have an MLX equivalent: each new function is
  checked before it is used.
- All the code in classes (no module-level functions).
- `(x, y)` coordinates everywhere, `grid[y][x]` for the grid.
- Never a traceback: a clear message and a default value, or back to the
  menu.

## Use of AI

We both used an AI assistant (Claude) to explain concepts and errors, review
our code, find bugs, estimate the workload and discuss choices.

- **mben-mer**: it also wrote some parts on request (target correction,
  collisions based on the on-screen position, level loading, a rewrite of the
  parser, edible mode in `Ghost`, `Patroller`).
- **badekeul**: it also wrote some parts on request (docstrings and their
  English translation, part of the HUD and of the cheat menu, crash-safe image
  loading, `Makefile`, packaging) and generated the `white_ghost.png` and
  `*_dim.png` sprites with a script. The background images (HUD, highscores,
  end screen, instructions, checkboxes, font sheets) were made with Claude
  Design, on imposed coordinates so that the code can write inside them.

Each part was read and tested, and reworked so that we can explain and
change it during the defense.
