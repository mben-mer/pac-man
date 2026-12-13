# Acceptance tests

"After fix" means a bug found by the test, then fixed (see
[`problems_and_solutions.md`](problems_and_solutions.md)).

## Configuration

| Test case | Expected result | Result |
|---|---|---|
| Missing file | Message, default configuration | ✅ |
| Invalid JSON | Message with line and column, default configuration | ✅ |
| Root `42` or `[1, 2]` | Message, default configuration | ✅ (after fix) |
| Indented `#` comment | Ignored | ✅ |
| `"lives": true` | Refused (boolean), default value | ✅ |
| Value out of bounds | Message, default value | ✅ |
| Missing / unknown key | Message, default value / key ignored | ✅ |
| Fewer than 10 levels | Completed with the default levels | ✅ |
| Invalid level in the list | Level skipped, its number given in the message | ✅ |
| Maze larger than 28 | Refused by the parser, or back to the menu without a traceback | ✅ |

## Ghosts and gameplay

| Test case | Expected result | Result |
|---|---|---|
| Ghost on Pac-Man's cell | No crash, ghost does not move | ✅ |
| Target outside the grid or inside the "42" | Moved to the closest free cell | ✅ |
| Pincer (3 known positions) | Targets `(10, 5)`, `(6, 2)`, `(7, 7)` | ✅ |
| Contact with a ghost | Only one life lost, everyone put back | ✅ |
| More pac-gums requested than free cells | Every cell filled, message | ✅ |
| Super pac-gum | Ghosts edible, blinking at the end, back to normal | ✅ |
| Edible ghost | Moves away from Pac-Man | ✅ |
| Eaten ghost | Back to its corner, waits before leaving again | ✅ |
| Waiting ghost | Blinks, cannot kill Pac-Man | ✅ |
| Start of a level | Ghosts released at 1, 2, 4 and 5 seconds | ✅ |
| Patroller with Pac-Man far away | Goes around the four corners | ✅ |
| Patroller between its two thresholds | Keeps its decision, no oscillation | ✅ |
| Ghost speed | 24 frames per cell at level 1, one less per level, never fewer than 16 | ✅ (after fix) |
| Level sequence | All 10 levels played, win after the last one | ✅ (after fix) |
| Last pac-gum eaten | Its points counted before the next level | ✅ (after fix) |
| Timer at zero | One life lost, everyone put back, timer restarted | ✅ |

## Rendering, menus and HUD

| Test case | Expected result | Result |
|---|---|---|
| Mazes from 14×10 to 28×28 | All displayed between the two HUD panels, no overflow | ✅ |
| Missing or corrupted image | Message with the path, clean exit | ✅ (after fix) |
| Non-ASCII character in a text | Shown as `?` | ✅ |
| Arrows / WASD / ZQSD navigation in each menu | Selected row in yellow, Enter confirms | ✅ |
| Pause | Timer stopped; Esc resumes the game | ✅ |
| HUD | Score, best score, lives, level, time, pac-gums left updated at each frame | ✅ |
| More than 4 lives | One icon and "xN" | ✅ |

## Highscores and end screen

| Test case | Expected result | Result |
|---|---|---|
| Missing file | Empty list, no message, file created at the first save | ✅ |
| Invalid JSON or wrong structure | Message, empty list | ✅ |
| Invalid entry (negative score, boolean, name too long) | Entry skipped | ✅ |
| More than 10 scores | Only the 10 best kept, decreasing order | ✅ |
| Two equal scores | The oldest stays first | ✅ |
| Score above 99,999,999 | Capped everywhere (end screen, file, HUD) | ✅ |
| Save impossible (permissions) | Message, no crash | ✅ |
| Empty name or only spaces | Enter does nothing | ✅ |
| Name longer than 10 characters | Typing stops at 10 | ✅ |
| Esc on the end screen | Back without saving | ✅ |

## Cheat mode

| Test case | Expected result | Result |
|---|---|---|
| Invincible | No life lost to a ghost, edible ghosts still edible, timer still deadly | ✅ (after fix) |
| Freeze ghosts | Ghosts and their timers stopped | ✅ |
| Speed | Pac-Man twice as fast, no pac-gum skipped | ✅ |
| Infinite time | Timer stopped | ✅ |
| +1 life, skip level | Applied once, reset for a new game | ✅ |
| "CHEAT ON" | Shown as soon as a cheat is on | ✅ |

## Full runs

| Run tested | Expected result | Result |
|---|---|---|
| `make run`: menu → game → 10 levels → win → name → highscores | Everything follows, final score saved and shown | ✅ (after the last-level fix) |
| Losing every life | "Game over" end screen, score offered for the top 10 | ✅ |
| Pause → cheats → resume | Cheats applied at once, timer stopped during the pause | ✅ |
| New game after a finished game | Score, lives and level reset, active cheats kept | ✅ |
| Generator error or missing image during a game | Message, back to the main menu | ✅ |
| 30 different maze sizes (automatic test) | Every cell reachable, correct display | ✅ |
| Random keys for 60,000 frames (automatic test) | No crash | ✅ |

## Tools and packaging

| Test case | Result |
|---|---|
| `make lint` (flake8 + mypy) | ✅ 0 errors |
| `make lint-strict` | ✅ 0 errors |
| `make run` with another config (`CONFIG=`) | ✅ |
| `make package`: executable + `config.json` + `HOW_TO_PLAY.txt` + zip | ✅ |
| Executable started from the project root | ✅ |
| Executable started from another folder | ✅ (after the path fix) |
| Packaged game without an argument: reads the `config.json` next to it | ✅ |
| Packaged game: reads the `highscore.json` next to it | ✅ |
| Packaged game: score saved, still there at the next launch (macOS and Linux) | ✅ |
| Build and run on a 42 Linux machine | ✅ |
