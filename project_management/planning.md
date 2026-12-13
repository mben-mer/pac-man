# Planning: planned and done

## Initial estimate (25 October, mben-mer)

From the subject, the project was estimated at **3 to 4 weeks for two people
full time**, or **5 to 7 weeks part time** (about 30 to 40 person-days).

## Planned schedule

| Week | Goal | Owner |
|---|---|---|
| 1 | Config parsed, maze displayed, Pac-Man moving, test PyInstaller build | mben-mer (config, build), badekeul (display) |
| 2 | Pac-gums, score, ghosts that chase and flee, lives | mben-mer |
| 3 | Levels, timer, pause, highscores | mben-mer (levels), badekeul (pause, highscores) |
| 4 | All the screens, name entry, cheat mode | badekeul |
| 5 | Final packaging, itch.io, robustness (broken configs) | both |
| 6 | README, project management, cross-review, buffer | both |

## Done

| Date | mben-mer | badekeul |
|---|---|---|
| 25 Oct. | Analysis and translation of the subject, estimate, analysis of the `mazegenerator` package | |
| 27 Oct. | Environment (uv, venv), config parsing, choice of the validation format, GitHub repository | |
| 29 Oct. | Invited the teammate to the repository | First commit: window and first pygame tests |
| 6 Nov. | BFS for one ghost (written in less than an hour) | |
| 8 Nov. | | MLX-style rendering layer (`Image`, `Screen`), sprite display, layout with side HUD, Pac-Man animation, Python version for uv |
| 11 Nov. | BFS integration, abstract `Ghost` class, `Chaser` and `Ambusher` | |
| 13 Nov. | Fix for invalid targets (closest free cell) | Task list (`TO_DO.md`) |
| 15 Nov. | Collisions based on the on-screen position, `Pincer` | |
| 17 Nov. | `Game` / `Level` split, level loading, new game, parser fixes, first PyInstaller build, merge conflict resolved | |
| 18 Nov. | | Instructions screen, bitmap font (character sheet) |
| 22 Nov. | | Highscores (file, validation, top 10), highscores screen, end screen with name entry, coloured fonts |
| 27 Nov. | | In-game HUD panels, removal of the help band from the menus |
| 28 – 30 Nov. | Pac-gums and super pac-gums, edible mode in `Ghost`, fleeing, staggered release, harmless waiting ghosts, `Patroller` (replaces `Shy`), points per ghost, fix of the level sequence | Score and level timer, HUD values, fix of the win at the last level |
| 1 – 2 Dec. | Ghost speed-up per level, mypy error in the parser | Cheat menu (6 options), Esc to resume, lives as "xN", blinking ghost sprites, clean flake8 and mypy, docstrings, ZQSD, crash-safe image loading, new instructions screen |
| 4 Dec. | | `Makefile`, fixed ghost speed per level, cleaned config, hidden pygame banner |
| 12 Dec. | Project management | Pac-gum randomness, progressive default levels, README (English and French), packaging (double-click, highscores kept, `make package`, `HOW_TO_PLAY.txt`), project management |
| 13 Dec. | | Docstrings and project management translated into English, itch.io page |

## Gaps between planned and actual

- **Packaging**: the risk was known from the start, but the first build was
  only made on 17 November (week 4 instead of week 1). It revealed a path
  problem, fixed the same day. The final version (double-click, highscores
  kept, instructions, `make package`) was only done on 12 December, and the
  [itch.io page](https://razatlab1.itch.io/pac-man-42) on 13 December, with the macOS and Linux builds.
- **The BFS took much less time than planned** (less than an hour instead of
  the estimated 3 to 4 hours). Its **integration** into the existing code took
  longer, because of coordinate conventions.
- **The ghost AI was reworked several times**: the fourth ghost was first a
  `Shy` ghost, then replaced by a `Patroller`, because its behaviour did not
  feel good in game.
- **The `Game` / `Level` split was not planned.** It became necessary to
  handle several levels, and required a restructuring of the project that
  caused a merge conflict.
- **Rendering took longer than planned.** The MLX equivalence rule forbids
  `pygame.transform` and `pygame.font`: sprite resizing and a bitmap font had
  to be written by hand. The layout was also redone once (scaling by an
  integer factor made a maze drop from 728 to 390 px between 14×14 and
  15×15).
- **The HUD came in week 5 instead of week 4**, because it depended on the
  score and the timer.
- **The cheat mode was not detailed at first.** It became a six-option menu,
  also useful to test quickly and for the reviewer.
- The code has been functionally complete since 4 December.
