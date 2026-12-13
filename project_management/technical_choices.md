# Technical choices and their reasons

## Configuration and maze (mben-mer)

| Choice | Rejected alternative | Reason |
|---|---|---|
| Config validated with a **rules dictionary** (`RULES`) | Pydantic | The subject asks to **replace** an invalid value with a default value; Pydantic is designed to **reject**. The dictionary is simpler to explain, and adding a key takes one line. |
| An invalid value gives a **message + default value** | Stopping the program | Required by the subject (chapter V.3): never a traceback, keep going. |
| Unreadable config file: **default configuration** | Stopping the program | Consistent with the rest of the parsing: a missing file is the same as every value missing. |
| **One level created at a time** | Creating the 10 levels at start-up | Faster start, generator errors handled at the right moment, new game possible. |
| `try/except Exception` around the generator | Protecting nothing | The package comes from another group, documents no `raise`, and will be reinstalled as-is for the review. |

## Ghosts and game mechanics (mben-mer)

| Choice | Rejected alternative | Reason |
|---|---|---|
| **Abstract `Ghost` class**, one subclass per behaviour | One BFS per ghost | Only the target changes from one ghost to another (*template method* pattern): the BFS, the target correction and the movement are written once. |
| **Different targets** for each ghost | Forbidding cells already taken by other ghosts | Forbidding cells blocks the ghosts in the corridors (the player only has two neighbours). Varying the target spreads the ghosts without that risk. |
| Two distance thresholds for the ghosts that switch modes | One threshold | With a single threshold, the ghost oscillates on the spot at the limit (hysteresis). |
| Collisions on the **on-screen position** | Comparing logical cells | Logical positions jump at the end of a step: collisions too early, or crossings not detected. |
| Pac-gums drawn with `random.Random().sample` | `random.choice` in a loop, global `random` module | `sample` avoids duplicates; a dedicated instance is not reset by the maze generator (which calls `random.seed`). |
| Pac-gums stored in a **`set` of positions** | One object per pac-gum | A pac-gum has no state and no behaviour; the `set` makes lookup and removal immediate. |
| Edible mode handled **by each ghost** | Handled by the level | An object should not change the internal state of another; the level only triggers the mode. |

## Rendering and layout (badekeul)

| Choice | Rejected alternative | Reason |
|---|---|---|
| **Our own** rendering layer (`Image`, `Screen`) that only handles pixels | Calling pygame's drawing functions directly | Subject rule: only functions with an MLX equivalent are allowed. `Screen` matches an MLX image, `Image` an image loaded from a file. |
| **Resizing written by hand** (nearest neighbour, non-integer factor) | `pygame.transform.scale` | No MLX equivalent. A small pixel irregularity is accepted. |
| **Fixed 1280×768 window** | Resizable window | MLX cannot resize while keeping proportions, and the menu images have a fixed size. 768 high so that the margin and the maze fit. |
| **Two 200 px HUD panels**, maze centred between them | HUD above or below | The screen is 16:9 and the mazes are nearly square: the space on the sides was wasted. The subject asks for an always-visible HUD. |
| **Free cell size**: the largest integer that fits | Scaling by an integer factor | The maze always keeps roughly the same size on screen, with no jump between two sizes. |
| **Sprite = 62 % of the cell** | Sprite filling the cell | At 89 %, the sprites seemed to touch the 1-pixel walls. |
| **Minimum cell of 26 px** (16 / 0.62) | Letting the sprites shrink | A sprite smaller than 16 px would be distorted. This limits mazes to 28×28, a bound used again in the parser. |
| **Bitmap font**: a PNG sheet of ASCII characters | `pygame.font` | No MLX equivalent (MLX has only one text size), and the pixel-art look fits the game. |
| **Colour in the image** (a white sheet, a yellow sheet) | Recolouring the text when drawing | Simpler: drawing text is just copying pixels. |
| **One `Font` per size**, grouped in a `Fonts` class | A dictionary of fonts | Resizing is slow, so it is done once at load time. A class lets mypy catch a typo in a name. |

## Highscores, game and cheats (badekeul)

| Choice | Rejected alternative | Reason |
|---|---|---|
| Highscores as a **list of (name, score)** | Dictionary name → score | The same name may appear twice. Stable sort: with equal scores, the oldest stays first. |
| **Maximum score 99,999,999** | No limit | The frame shows 24 characters. Like arcade machines, the counter stops. Applied everywhere: file, end screen, HUD. |
| **Fixed path** for the highscore file | `highscore_filename` key in the config | The subject only suggests it. A fixed path avoids losing the scores when changing config. |
| Name entry with **`event.key`** | `event.unicode` | Matches the MLX key codes. SDL2 translates the AZERTY number row. |
| Timer **counted in frames** (60 per second) | System clock | The pause stops the timer with no extra code, and only the MLX loop is needed. |
| End of the timer: **one life lost**, everyone put back, timer restarted | Game lost directly | The subject leaves the choice. Fairer for the player. |
| Cheats in a **state class** (`Cheats`) read by the level | Global variables | "Everything in classes" rule. The menu changes the state, the level reads it at each frame. |
| Speed cheat = **Pac-Man updated twice per frame** | Lowering his `MOVE_DELAY` | Changing the delay in the middle of a step can block Pac-Man (the test is `==`). Pac-gums are eaten in the same loop, nothing is skipped. |
| Highscores **saved even with cheats** | Disabling them | The reviewer must be able to test the whole flow quickly. |
| Waiting ghost **dimmed** (colours × 0.45) and blinking | Making it disappear, or turning it white | It stays visible even when frozen. White already means "edible". |
| Ghost speed-up with a **floor of 16 frames per cell** | No limit, or 14 | Ghosts always stay slower than Pac-Man (14 frames per cell). |
| Missing image: **`OSError` with the path**, message, clean exit | Letting it crash | Never a traceback. During a level, back to the main menu. |

## Packaging (both)

| Choice | Rejected alternative | Reason |
|---|---|---|
| **A single PyInstaller executable** that bundles the images | A folder with all the files | Simpler to download and launch. |
| Packaged game without an argument: **`config.json` next to the executable** | Requiring the argument, or a config hidden in the executable | The player can launch with a double-click and edit the config. `python3 pac-man.py config.json` does not change. |
| **Highscores next to the executable** | In PyInstaller's folder (`_MEIPASS`) | `_MEIPASS` is a temporary folder created again at each launch: the scores would be lost. |
