*This project has been created as part of the 42 curriculum by badekeul, mben-mer.*

**[English](#pac-man-en-version)** | **[Français](#pac-man-version-fr)**

# Pac-Man (EN version)

## Description

A Pac-Man–style arcade game written in Python, played in a 1280×768 window.
The player guides Pac-Man through a maze, eats every pac-gum to clear the level
and avoids four ghosts, each with its own way of hunting. Eating a super
pac-gum (the strawberry in each corner) turns the ghosts blue for a few
seconds, and Pac-Man can then eat them.

- **10 levels** (configurable). Level 1 uses a fixed seed, so it is always the
  same maze. The later levels are random. Mazes come from the
  **A-Maze-ing package assigned by another group** (`mazegenerator` 2.1.0),
  used as-is.
- **Time limit** for each level, **3 lives**, and the score and lives carry over
  from one level to the next.
- **Four ghost behaviours**: chaser, ambusher, pincer and patroller. Ghosts
  get faster at each level.
- **Persistent top 10 highscores** with player names.
- **Full menu system**: main menu, instructions, highscores, pause, cheat
  menu, and victory / game-over screens where the player enters a name.
- **Cheat mode** for peer review: invincible, freeze ghosts, speed, infinite
  time, extra life, skip level.
- **Robust**: a broken configuration, highscore file, maze generation or image
  never produces a Python traceback.

The subject allows pygame only for functions that have an equivalent in the
**MiniLibX** (MLX). The whole rendering is therefore done by copying pixels
into an off-screen image and putting that image in the window, like an MLX
program would (see [Implementation](#implementation)).

## Instructions

### Requirements

- Python **3.12+**
- [uv](https://docs.astral.sh/uv/) (dependency manager)
- Dependencies: `pygame >= 2.6.1` and the assigned `mazegenerator` wheel
  (`mazegenerator-2.1.0-py3-none-any.whl`, at the root of the repository)

### Makefile

| Rule | What it does |
|---|---|
| `make install` | Creates the virtual environment and installs the dependencies (`uv sync`) |
| `make run` | Starts the game: `uv run python pac-man.py config.json` |
| `make run CONFIG=other.json` | Starts the game with another configuration file |
| `make debug` | Starts the game under `pdb` |
| `make clean` | Removes `__pycache__`, `.mypy_cache`, `.pytest_cache`, `build`, `dist` |
| `make lint` | `flake8 .` and `mypy .` with the flags required by the subject |
| `make lint-strict` | `flake8 .` and `mypy . --strict` |
| `make package` | Builds the packaged game and its zip in `dist/` (see [Packaged version](#packaged-version)) |

### Running without the Makefile

```bash
uv sync
uv run python pac-man.py config.json
# or, inside the virtual environment:
python3 pac-man.py config.json
```

The program takes **exactly one argument**, the JSON configuration file. A
missing argument, or more than one, prints a usage message and exits cleanly.

### Controls

| Action | Keys |
|---|---|
| Move | Arrow keys, **WASD** (QWERTY) or **ZQSD** (AZERTY) |
| Navigate menus | Up / Down (or W/S, Z/S), **Enter** or **Space** to confirm |
| Pause / resume | **Esc** during the game (Esc again in the pause menu resumes) |
| Cheat menu | Pause → **CHEAT** |
| Enter a name (end screen) | Letters, digits, space; **Backspace**; **Enter** to save; **Esc** to leave without saving |

### Rules

- Clear a level by eating every pac-gum. Win the game by clearing every level.
- A ghost that touches Pac-Man costs a life, and everyone goes back to their
  starting cell. The game is over when no lives are left.
- When the level timer reaches 0, Pac-Man **loses a life**, everyone respawns
  and the timer restarts. The subject lets us choose what happens.
- Super pac-gum: the ghosts turn blue and flee for about 8 seconds, then blink
  white before going back to normal. An eaten ghost goes back to its corner and
  waits there for 5 seconds.
- At the start of a level the ghosts leave their corners one after the other.
  A waiting ghost is drawn dimmed and blinking, and it is harmless.

### Packaged version

The game is packaged with **PyInstaller** from the spec at the root
(`pacman.spec`: one executable that bundles the `assets/` folder).

```bash
make package
```

This builds `dist/pacman`, copies `config.json` and `HOW_TO_PLAY.txt` next to
it and zips the three files into `dist/pacman-<os>.zip` (for example
`pacman-darwin.zip` on macOS, `pacman-linux.zip` on Linux). PyInstaller only
builds for the system it runs on, so the package is built once per system.

- **Launch**: double-click `pacman`, or run `./pacman` from a terminal. With no
  argument, the packaged game reads the `config.json` **next to the
  executable**, so the player can edit it. `./pacman other.json` uses another
  file. `python3 pac-man.py config.json` is unchanged.
- **Highscores** are saved in `highscore.json` **next to the executable**, so
  they are kept from one launch to the next.
- **In-package instructions**: `HOW_TO_PLAY.txt` (launch, controls, rules,
  cheats, configuration keys, highscores).

> **TODO before submission**: itch.io link (unlisted build) and Linux build.
> See [`gestion_de_projet_commun/reste_a_faire.md`](gestion_de_projet_commun/reste_a_faire.md).

## Configuration

The configuration is a JSON file. Lines whose first non-blank character is `#`
are **comments** and are ignored. Line numbers are kept, so JSON error
messages still point to the right line.

```json
{
    # one object per level, played in this order
    "level": [
        {"width": 14, "height": 10},
        {"width": 14, "height": 11}
    ],
    "lives": 3,
    "pacgum": 999,
    "points_per_pacgum": 10,
    "points_per_super_pacgum": 100,
    "points_per_ghost": 200,
    "seed": 42,
    "level_max_time": 120
}
```

### Keys

| Key | Type | Bounds | Default | Meaning |
|---|---|---|---|---|
| `level` | list of `{"width", "height"}` | width 14..28, height 10..28 | 10 levels from 14×10 to 17×17 | Maze size of each level, in cells |
| `lives` | int | 1..9 | 3 | Lives at the start of the game |
| `pacgum` | int | 1..1000 | all free cells | Pac-gums placed in each level |
| `points_per_pacgum` | int | 0..10 000 | 10 | Points for a pac-gum |
| `points_per_super_pacgum` | int | 0..100 000 | 50 | Points for a super pac-gum |
| `points_per_ghost` | int | 0..100 000 | 200 | Points for an edible ghost |
| `seed` | int | 1..2³¹ | 42 | Seed of the first level's maze |
| `level_max_time` | int | 10..600 | 120 | Time limit of a level, in seconds |

### Faulty configuration

The rule: **print a clear warning on stderr, use a safe default, keep going.**

- File missing or unreadable, invalid JSON (with line and column), or a root
  that is not an object: the whole default configuration is used.
- Missing key, wrong type (booleans are rejected for integers) or value out of
  bounds: that key alone takes its default value.
- Unknown keys are ignored.
- A level that is not an object, or that has an invalid or missing
  `width`/`height`, is skipped and its number is given in the warning. If
  fewer than 10 levels remain, the default levels fill the list up to 10.
- `pacgum` larger than the number of free cells: every free cell gets a
  pac-gum and a warning says how many were placed. The shipped config uses
  `999` on purpose so that every maze is always full, like in the original
  arcade game.

The size bounds (≤ 28) come from rendering. A cell is never smaller than
26 px, so a sprite is never shrunk below its 16 px size, and 28 cells is the
most that fits in the maze area. If a level still cannot be displayed, the
game goes back to the main menu with a message.

## Highscore

- **Storage**: `highscore.json`, at the root of the project (next to the
  executable in the packaged game, so scores are kept between launches):
  `{"highscores": [{"name": ..., "score": ...}, ...]}`.
- **Top 10**, sorted by score from best to worst. The sort is stable, so with
  equal scores the older entry stays first. A list of (name, score) pairs is
  used rather than a dictionary, because the same name may appear several
  times.
- **Names**: 1 to 10 characters, ASCII letters, digits and spaces, not only
  spaces. Typing stops at 10 characters, and Enter does nothing until the name
  is valid.
- **Scores**: non-negative integers, capped at **99 999 999**. The frames on
  screen hold 24 characters, so the counter stops there, like arcade machines
  do. The cap is applied everywhere: HUD, end screen, file.
- **Loaded once at start-up** into one shared `Highscores` object, used by the
  highscores screen, the end screen and the HUD (best score). **Saved at the end
  of a game**, when the player confirms a name. Esc leaves without saving.
- **Robustness**: a missing file gives an empty list, silently (first launch),
  and the file is created at the first save. An unreadable file, invalid JSON
  or wrong structure gives an empty list and a warning. An invalid entry is
  skipped. A failed save prints a warning and the game continues.
- **Why a fixed path** instead of the `highscore_filename` key that the subject
  suggests: the scores do not depend on the config file used, so the reviewer
  can change the configuration during the defense without losing them.
- Scores are saved even when cheats were used, so that the reviewer can test
  the whole flow quickly.

## Maze Generation

Mazes come from the assigned A-Maze-ing package, `mazegenerator` 2.1.0,
installed from the wheel at the root and **never modified**. Our code adapts
to its interface:

```python
from mazegenerator import MazeGenerator

maze = MazeGenerator((width, height), seed=seed, perfect=False)
grid = maze.maze          # grid[y][x], one integer per cell
```

- **One level is generated at a time**, when it starts (`Game.load_level`).
- **Level 1** uses the `seed` from the config (42 by default). **The later
  levels** use `seed=0`, which gives a random maze.
- **`perfect=False`** creates loops, so there are Pac-Man–style corridors
  instead of a tree of dead ends.
- **Grid format**: each cell is a 4-bit mask of its walls (north 1, east 2,
  south 4, west 8). Cells equal to 15 are fully closed and form the "42"
  pattern in the middle. Nothing is placed on them and no entity can reach
  them.
- **Things we found in the package**: the size is passed as
  `size=(width, height)`, not `width=`/`height=` as its README says. It resets
  Python's **global** `random` (so our pac-gums use their own `random.Random()`
  instance). It crashes or returns a wrong grid for tiny sizes, and prints
  messages below 14×10. That is why the parser enforces width ≥ 14 and
  height ≥ 10.
- **Errors**: generation is wrapped in `try/except Exception`, because the
  package documents no exception and will be reinstalled as-is at the defense.
  On failure the game prints a message and returns to the main menu.
- **Placement** on the generated grid: Pac-Man starts on the free cell closest
  to the centre. The ghosts and the super pac-gums use the free cells closest
  to the four corners. Pac-gums are drawn at random among the remaining free
  cells.

## Implementation

### Rendering compatible with MLX

- `Screen` is an off-screen pixel buffer, the equivalent of an MLX image. Each
  frame, everything is drawn into it and then it is put in the window once
  (`mlx_put_image_to_window`).
- `Image` loads a PNG (`mlx_png_file_to_image`), and **resizes it ourselves**
  (nearest neighbour, fractional factor allowed), because
  `pygame.transform` has no MLX equivalent.
- **Text** uses a **bitmap font**: one PNG sheet of 16×6 glyphs (ASCII
  32–126, any other character is shown as `?`), cut with
  `Screen.draw_image_part`. `pygame.font` is not used. There are two coloured
  sheets (white/blue and yellow/orange). One `Font` is created per size at
  start-up, and they are grouped by role in `Fonts`.
- **Layout**: fixed 1280×768 window, two 200 px HUD panels, and the maze
  centred between them. The cell size is the largest integer that fits, so
  every maze fills the screen. Sprites take **62 %** of a cell, so that they do
  not seem to touch the 1 px walls.
- The game uses only events and the main loop (`mlx_hook`, `mlx_loop_hook`):
  no `key.get_pressed`, no `pygame.draw`.

### Game loop and timing

- Fixed **60 frames per second**. Everything is counted in **frames**: steps,
  timer, edible mode, ghost waits. So pausing stops everything without extra
  code.
- Pac-Man takes 14 frames per cell (about 4.3 cells/s). A ghost takes 24 frames
  per cell at level 1, one frame less at each level, never fewer than 16, so they stay slower
  than Pac-Man.
- Entities move **cell by cell** on the logical grid and are drawn **between
  two cells** according to the step's progress, so the movement looks smooth.
  Pac-Man's mouth opens and closes once per cell. Arrow presses are buffered,
  so a turn is taken as soon as the corridor allows it.
- **Collisions** compare the positions that are actually drawn, not the
  logical cells. Otherwise entities could cross each other without touching,
  or touch too early.

### Ghosts

All ghosts share one **breadth-first search** (shortest path in the maze). A
subclass only chooses its **target** (template method):

| Ghost | Target |
|---|---|
| `Chaser` | Pac-Man's cell |
| `Ambusher` | 4 cells ahead of Pac-Man, in his direction |
| `Pincer` | The point opposite the Chaser around Pac-Man, to trap him between them |
| `Patroller` | Goes around the four corners. Chases Pac-Man when he is closer than 5 cells, and goes back to patrolling beyond 9 cells. The two thresholds stop it from hesitating at the limit |

A target outside the grid or inside the "42" is replaced by the closest free
cell. **Edible** ghosts flee: at each cell they take the direction that moves
them furthest from Pac-Man, and they only turn back when there is no other
choice. Release delays at the start of a level are 1, 2, 4 and 5 seconds.

### Cheat mode

From **Pause → CHEAT**. The HUD shows **CHEAT ON** while any cheat is active.

| Cheat | Effect |
|---|---|
| INVINCIBLE | Ghosts cannot take a life (edible ghosts can still be eaten; the timer still costs a life) |
| FREEZE GHOSTS | Ghosts and their timers stop |
| SPEED | Pac-Man is updated twice per frame. Pac-gums are eaten inside the same loop, so none is skipped |
| INFINITE TIME | The level timer stops |
| +1 LIFE | Adds one life (can be used again) |
| SKIP LEVEL | The current level is won immediately |

Toggles stay on for a new game, but one-shot requests are reset.

### Robustness

- No traceback: config, highscores, maze generation, level creation and images
  are all handled. A missing image raises `OSError` with its path. The entry
  point catches it and exits with a message. During a level, the game goes
  back to the main menu instead.
- `Ctrl+C` exits cleanly. The pygame banner is hidden.
- Checked by `make lint` and `make lint-strict` (0 error), by tests on broken
  configurations, and by automatic headless runs: random keys for 60 000
  frames, and 30 maze sizes checked for reachable cells.

## General Software Architecture

```
pac-man.py ── ConfigParser (src/parsing.py) ── config.json
     │
     └── App (src/app.py): window, 60 FPS loop, event dispatch
          │   owns: Screen, Fonts, Highscores, Cheats, Hud
          └── StateMachine (src/state_machine.py): the active State
               ├── MainMenu, PauseMenu, CheatMenu      (src/menus.py)
               ├── InstructionsScreen, HighscoresScreen, EndScreen
               └── Game (src/game.py): one whole game, lives, total score
                    └── Level (src/level.py): one level at a time
                         ├── maze grid   ← mazegenerator.MazeGenerator
                         ├── pac-gums / super pac-gums (sets of cells)
                         ├── PacMan                     (src/entities.py)
                         └── Ghost ×4 → Chaser, Ambusher, Pincer, Patroller
                                                         (src/ghosts.py)
```

| Module | Role |
|---|---|
| `pac-man.py` | Entry point: checks the arguments, reads the config, starts `App`, catches fatal errors |
| `src/parsing.py` | `ConfigParser`: reads JSON with `#` comments, validates every key against a rules table, applies defaults |
| `src/app.py` | `App`: creates the window and shared objects, runs the main loop |
| `src/state_machine.py` | `State` (abstract: `handle_event`, `update`, `draw`) and `StateMachine` (changes the active screen by name) |
| `src/menus.py` | All menus and screens, built on a common `Menu` base |
| `src/game.py` | `Game`: generates and creates each level, keeps score and lives across levels, detects victory and game over |
| `src/level.py` | `Level`: placement, pac-gums, timer, cheats, collisions, drawing the maze |
| `src/entities.py` | `Entity` (abstract, cell-by-cell movement), `PacMan`, `Ghost` (abstract: BFS, edible mode, flee, waits, blinking) |
| `src/ghosts.py` | The four `Ghost` subclasses, which only choose a target |
| `src/render.py` | `Image`, `Screen`, `Font`: pixel-level rendering with an MLX equivalent |
| `src/fonts.py` | `Fonts`: one font per role and size |
| `src/hud.py` | `Hud`: left panel (score, best, lives), right panel (level, time, pac-gums left, cheat flag) |
| `src/highscores.py` | `Highscores`: load, validate, insert, save the top 10 |
| `src/cheats.py` | `Cheats`: state of the cheat toggles and requests |
| `src/constants.py`, `src/colors.py` | Window, layout, paths, colours |

**Design rules**: everything lives in classes (no module-level functions), and
shared logic is reused by composition or inheritance. Shared objects
(`Highscores`, `Cheats`, `Fonts`) are created once and passed by reference.
The HUD reads values from the game each frame and does not store them.
Coordinates are `(x, y)` everywhere, and only grid access is written
`grid[y][x]`.

## Project Management

We split the work by domain so that each of us worked mostly in our own files:

- **mben-mer**: analysis of the subject and of the maze package,
  configuration parsing, ghost AI (BFS and the four behaviours), game mechanics
  (pac-gums, edible mode, staggered release), `Game` / `Level` structure, first
  PyInstaller build, GitHub repository and Kanban.
- **badekeul**: MLX-compatible rendering and layout, bitmap font, every menu
  and screen, highscores, HUD, score and level timer, cheat mode, ghost
  visuals, robustness of asset loading, Makefile and lint.

How we worked:

- **GitHub repository** and **Kanban board** (Backlog / Todo / In Progress /
  Review / Done, with labels per module).
- **Workflow**: commit locally, `git fetch`, check conflicts with
  `git merge-tree`, `git pull --no-rebase`, run the game and `make lint` after
  every merge, then send the other person the list of changes.
- **Initial estimate**: 6 weeks of part-time work, compared week by week with
  what was actually done. The main gaps were packaging (planned for week 1,
  done late), the unplanned `Game` / `Level` restructuring, and the extra time
  spent on rendering because of the MLX constraint.
- Bugs that only showed up once our two parts were connected (last level never
  played, points of the last pac-gum lost, ghost speed-up with no effect,
  invincible blocking edible ghosts, pac-gums tied to the maze seed) are listed
  with their fixes.

Everything is in the project management folders:

- [`gestion_de_projet_commun/`](gestion_de_projet_commun/): overall planning,
  task split, architecture and interfaces, Git integration and conflicts,
  integration tests, remaining work.
- [`gestion_de_projet_badekeul/`](gestion_de_projet_badekeul/) and
  [`gestion_de_projet_mben-mer/`](gestion_de_projet_mben-mer/): each member's
  planning, technical choices, problems and solutions, risks, acceptance
  tests and personal review.

These documents are written in French.

## Resources

### References

- [pygame documentation](https://www.pygame.org/docs/): display, image,
  event, time
- [MiniLibX documentation (42 Docs)](https://harm-smits.github.io/42docs/libs/minilibx):
  to check that each pygame function used has an MLX equivalent
- [The Pac-Man Dossier, Jamey Pittman](https://pacman.holenet.info/): original
  game rules, ghost behaviours, timings
- [Understanding Pac-Man Ghost Behavior, Chad Birch (GameInternals)](https://gameinternals.com/understanding-pac-man-ghost-behavior):
  chase / ambush / pincer targets
- [Breadth-first search (Wikipedia)](https://en.wikipedia.org/wiki/Breadth-first_search)
- [Python documentation](https://docs.python.org/3/): `json`, `abc`, `random`,
  `pathlib`, `collections.deque`
- [PyInstaller manual](https://pyinstaller.org/en/stable/): spec files,
  bundled data, `sys._MEIPASS`
- [uv documentation](https://docs.astral.sh/uv/), [mypy](https://mypy.readthedocs.io/),
  [flake8](https://flake8.pycqa.org/)
- README and interface of the assigned A-Maze-ing package (`mazegenerator`
  2.1.0)

### Use of AI

We both used an AI assistant (Claude), following the rules of the subject:
any code it produced was read, tested and reworked until we could explain it.

- **Understanding and planning**: explaining the subject and concepts (BFS,
  template method, hysteresis, MLX equivalents), estimating the workload,
  analysing risks.
- **Review and debugging**: reading our code, finding bugs (several of the
  bugs listed in the project management folders were found this way), and
  fixing flake8 and mypy errors.
- **Code written on request**, then reviewed:
  - *mben-mer's part*: correction of invalid ghost targets, collisions based on
    drawn positions, level loading, a rewrite of the parser, edible mode in
    `Ghost`, the `Patroller`.
  - *badekeul's part*: docstrings, parts of the HUD and of the cheat menu,
    crash-safe image loading, the Makefile.
- **Assets**: the menu backgrounds, HUD panels, instructions screen,
  checkboxes and coloured font sheets were made with Claude Design, on frame
  coordinates we chose so that the code can write inside them. The white and
  dimmed ghost sprites were generated by a script (colour swap, colours × 0.45).
- **Not delegated**: the overall design, the gameplay decisions (timer rule,
  cheats, layout, highscore rules) and the final choice between the proposed
  solutions.

---

# Pac-Man (version FR)

**[English](#pac-man-en-version)** | **[Français](#pac-man-version-fr)**

*Ce projet a été réalisé dans le cadre du cursus 42 par badekeul, mben-mer.*

## Description

Un jeu d'arcade dans l'esprit de Pac-Man, écrit en Python et joué dans une
fenêtre de 1280×768. Le joueur guide Pac-Man dans un labyrinthe : il doit
manger toutes les pacgums pour finir le niveau, en évitant quatre fantômes
qui ont chacun leur façon de chasser. Manger une super-pacgum (la fraise
dans chaque coin) rend les fantômes bleus pendant quelques secondes, et
Pac-Man peut alors les manger.

- **10 niveaux** (configurables). Le niveau 1 utilise une seed fixe : c'est
  toujours le même labyrinthe. Les niveaux suivants sont aléatoires. Les
  labyrinthes viennent du **package A-Maze-ing attribué par un autre groupe**
  (`mazegenerator` 2.1.0), utilisé tel quel.
- **Limite de temps** à chaque niveau, **3 vies**, et le score et les vies
  sont conservés d'un niveau à l'autre.
- **Quatre comportements de fantômes** : chasseur, embusqué, tenaille et
  patrouilleur. Les fantômes vont plus vite à chaque niveau.
- **Top 10 des highscores** sauvegardé, avec le nom des joueurs.
- **Système de menus complet** : menu principal, instructions, highscores,
  pause, menu de triche, et écrans de victoire / défaite où le joueur entre
  son nom.
- **Cheat mode** pour l'évaluation : invincible, fantômes figés, vitesse,
  temps infini, vie en plus, niveau suivant.
- **Robuste** : une configuration, un fichier de highscores, une génération
  de labyrinthe ou une image cassés ne produisent jamais de traceback Python.

Le sujet n'autorise pygame que pour les fonctions qui ont un équivalent dans
la **MiniLibX** (MLX). Tout le rendu se fait donc en copiant des pixels dans
une image hors écran, puis en mettant cette image dans la fenêtre, comme le
ferait un programme MLX (voir la section « Implémentation » plus bas).

## Instructions

### Prérequis

- Python **3.12+**
- [uv](https://docs.astral.sh/uv/) (gestionnaire de dépendances)
- Dépendances : `pygame >= 2.6.1` et le wheel `mazegenerator` attribué
  (`mazegenerator-2.1.0-py3-none-any.whl`, à la racine du dépôt)

### Makefile

| Règle | Ce qu'elle fait |
|---|---|
| `make install` | Crée l'environnement virtuel et installe les dépendances (`uv sync`) |
| `make run` | Lance le jeu : `uv run python pac-man.py config.json` |
| `make run CONFIG=autre.json` | Lance le jeu avec un autre fichier de configuration |
| `make debug` | Lance le jeu sous `pdb` |
| `make clean` | Supprime `__pycache__`, `.mypy_cache`, `.pytest_cache`, `build`, `dist` |
| `make lint` | `flake8 .` et `mypy .` avec les options demandées par le sujet |
| `make lint-strict` | `flake8 .` et `mypy . --strict` |
| `make package` | Construit le jeu packagé et son zip dans `dist/` (voir « Version packagée » plus bas) |

### Lancer sans le Makefile

```bash
uv sync
uv run python pac-man.py config.json
# ou, dans l'environnement virtuel :
python3 pac-man.py config.json
```

Le programme prend **exactement un argument**, le fichier de configuration
JSON. Sans argument, ou avec plus d'un, il affiche un message d'usage et
s'arrête proprement.

### Contrôles

| Action | Touches |
|---|---|
| Se déplacer | Flèches, **WASD** (QWERTY) ou **ZQSD** (AZERTY) |
| Naviguer dans les menus | Haut / Bas (ou W/S, Z/S), **Entrée** ou **Espace** pour valider |
| Pause / reprise | **Échap** pendant la partie (Échap à nouveau dans le menu pause pour reprendre) |
| Menu de triche | Pause → **CHEAT** |
| Entrer un nom (écran de fin) | Lettres, chiffres, espace ; **Retour arrière** ; **Entrée** pour sauvegarder ; **Échap** pour quitter sans sauvegarder |

### Règles

- On finit un niveau en mangeant toutes les pacgums. On gagne la partie en
  finissant tous les niveaux.
- Un fantôme qui touche Pac-Man lui coûte une vie, et tout le monde revient
  à sa case de départ. La partie est perdue quand il ne reste plus de vie.
- Quand le chrono du niveau arrive à 0, Pac-Man **perd une vie**, tout le
  monde est replacé et le chrono repart. Le sujet nous laisse choisir ce qui
  se passe.
- Super-pacgum : les fantômes deviennent bleus et fuient pendant environ
  8 secondes, puis clignotent en blanc avant de redevenir normaux. Un fantôme
  mangé retourne dans son coin et y attend 5 secondes.
- Au début d'un niveau, les fantômes sortent de leur coin l'un après l'autre.
  Un fantôme en attente est affiché atténué et clignote, et il est inoffensif.

### Version packagée

Le jeu est packagé avec **PyInstaller** à partir du spec à la racine
(`pacman.spec` : un seul exécutable qui embarque le dossier `assets/`).

```bash
make package
```

Cette commande construit `dist/pacman`, copie `config.json` et
`HOW_TO_PLAY.txt` à côté et zippe les trois fichiers dans
`dist/pacman-<système>.zip` (par exemple `pacman-darwin.zip` sur macOS,
`pacman-linux.zip` sur Linux). PyInstaller ne construit que pour le système
sur lequel il tourne : le paquet est donc construit une fois par système.

- **Lancement** : double-clic sur `pacman`, ou `./pacman` dans un terminal.
  Sans argument, le jeu packagé lit le `config.json` **à côté de
  l'exécutable**, que le joueur peut modifier. `./pacman autre.json` utilise un
  autre fichier. `python3 pac-man.py config.json` ne change pas.
- **Les highscores** sont enregistrés dans `highscore.json` **à côté de
  l'exécutable** : ils sont conservés d'un lancement à l'autre.
- **Instructions dans le paquet** : `HOW_TO_PLAY.txt` (lancement, contrôles,
  règles, triches, clés de configuration, highscores).

> **À FAIRE avant le rendu** : lien itch.io (build non listé) et build Linux.
> Voir [`gestion_de_projet_commun/reste_a_faire.md`](gestion_de_projet_commun/reste_a_faire.md).

## Configuration

La configuration est un fichier JSON. Les lignes dont le premier caractère
non blanc est `#` sont des **commentaires** et sont ignorées. Les numéros de
ligne sont conservés, donc les messages d'erreur JSON pointent toujours vers
la bonne ligne.

```json
{
    # un objet par niveau, joués dans cet ordre
    "level": [
        {"width": 14, "height": 10},
        {"width": 14, "height": 11}
    ],
    "lives": 3,
    "pacgum": 999,
    "points_per_pacgum": 10,
    "points_per_super_pacgum": 100,
    "points_per_ghost": 200,
    "seed": 42,
    "level_max_time": 120
}
```

### Clés

| Clé | Type | Bornes | Défaut | Rôle |
|---|---|---|---|---|
| `level` | liste de `{"width", "height"}` | largeur 14..28, hauteur 10..28 | 10 niveaux de 14×10 à 17×17 | Taille du labyrinthe de chaque niveau, en cases |
| `lives` | int | 1..9 | 3 | Vies au début de la partie |
| `pacgum` | int | 1..1000 | toutes les cases libres | Pacgums posées dans chaque niveau |
| `points_per_pacgum` | int | 0..10 000 | 10 | Points pour une pacgum |
| `points_per_super_pacgum` | int | 0..100 000 | 50 | Points pour une super-pacgum |
| `points_per_ghost` | int | 0..100 000 | 200 | Points pour un fantôme mangeable |
| `seed` | int | 1..2³¹ | 42 | Seed du labyrinthe du premier niveau |
| `level_max_time` | int | 10..600 | 120 | Limite de temps d'un niveau, en secondes |

### Configuration invalide

La règle : **afficher un message clair sur stderr, utiliser une valeur par
défaut sûre, continuer.**

- Fichier absent ou illisible, JSON invalide (avec ligne et colonne), ou
  racine qui n'est pas un objet : toute la configuration par défaut est
  utilisée.
- Clé manquante, mauvais type (les booléens sont refusés pour les entiers)
  ou valeur hors bornes : seule cette clé prend sa valeur par défaut.
- Les clés inconnues sont ignorées.
- Un niveau qui n'est pas un objet, ou dont `width`/`height` est invalide ou
  manquant, est ignoré, et son numéro est donné dans le message. S'il reste
  moins de 10 niveaux, les niveaux par défaut complètent la liste jusqu'à 10.
- `pacgum` plus grand que le nombre de cases libres : chaque case libre
  reçoit une pacgum, et un message indique combien ont été posées. La config
  fournie utilise `999` exprès, pour que chaque labyrinthe soit toujours
  rempli, comme dans le jeu d'arcade original.

Les bornes de taille (≤ 28) viennent du rendu. Une case ne fait jamais moins
de 26 px, pour qu'un sprite ne soit jamais rétréci sous sa taille de 16 px,
et 28 cases est le maximum qui tient dans la zone du labyrinthe. Si un niveau
ne peut quand même pas être affiché, le jeu revient au menu principal avec un
message.

## Highscore

- **Stockage** : `highscore.json`, à la racine du projet (à côté de
  l'exécutable dans le jeu packagé, pour garder les scores d'un lancement à
  l'autre) :
  `{"highscores": [{"name": ..., "score": ...}, ...]}`.
- **Top 10**, trié du meilleur au moins bon score. Le tri est stable : à
  score égal, l'entrée la plus ancienne reste devant. On utilise une liste de
  paires (nom, score) plutôt qu'un dictionnaire, parce que le même nom peut
  apparaître plusieurs fois.
- **Noms** : 1 à 10 caractères, lettres ASCII, chiffres et espaces, pas
  uniquement des espaces. La saisie s'arrête à 10 caractères, et Entrée ne
  fait rien tant que le nom n'est pas valide.
- **Scores** : entiers positifs ou nuls, plafonnés à **99 999 999**. Les
  cadres à l'écran contiennent 24 caractères, donc le compteur s'arrête là,
  comme sur les bornes d'arcade. Le plafond est appliqué partout : HUD, écran
  de fin, fichier.
- **Chargés une fois au démarrage** dans un seul objet `Highscores` partagé,
  utilisé par l'écran des highscores, l'écran de fin et le HUD (meilleur
  score). **Sauvegardés à la fin d'une partie**, quand le joueur valide un
  nom. Échap quitte sans sauvegarder.
- **Robustesse** : un fichier absent donne une liste vide, sans message
  (premier lancement), et le fichier est créé à la première sauvegarde. Un
  fichier illisible, un JSON invalide ou une mauvaise structure donnent une
  liste vide et un message. Une entrée invalide est ignorée. Une sauvegarde
  qui échoue affiche un message et le jeu continue.
- **Pourquoi un chemin fixe** plutôt que la clé `highscore_filename` suggérée
  par le sujet : les scores ne dépendent pas du fichier de configuration
  utilisé, donc l'évaluateur peut changer la configuration pendant la défense
  sans les perdre.
- Les scores sont sauvegardés même quand des triches ont été utilisées, pour
  que l'évaluateur puisse tester tout le parcours rapidement.

## Génération des labyrinthes

Les labyrinthes viennent du package A-Maze-ing attribué, `mazegenerator`
2.1.0, installé depuis le wheel à la racine et **jamais modifié**. C'est
notre code qui s'adapte à son interface :

```python
from mazegenerator import MazeGenerator

maze = MazeGenerator((width, height), seed=seed, perfect=False)
grid = maze.maze          # grid[y][x], un entier par case
```

- **Un seul niveau est généré à la fois**, quand il commence
  (`Game.load_level`).
- **Le niveau 1** utilise la `seed` de la config (42 par défaut). **Les
  niveaux suivants** utilisent `seed=0`, ce qui donne un labyrinthe aléatoire.
- **`perfect=False`** crée des boucles : on obtient des couloirs à la Pac-Man
  au lieu d'un arbre d'impasses.
- **Format de la grille** : chaque case est un masque de 4 bits pour ses murs
  (nord 1, est 2, sud 4, ouest 8). Les cases égales à 15 sont entièrement
  fermées et forment le motif « 42 » au milieu. Rien n'y est posé et aucune
  entité ne peut les atteindre.
- **Ce qu'on a découvert dans le package** : la taille se donne avec
  `size=(largeur, hauteur)`, pas `width=`/`height=` comme le dit son README.
  Il réinitialise le `random` **global** de Python (nos pacgums utilisent donc
  leur propre instance `random.Random()`). Il plante ou renvoie une grille
  fausse pour les très petites tailles, et affiche des messages en dessous de
  14×10. C'est pour ça que le parsing impose une largeur ≥ 14 et une
  hauteur ≥ 10.
- **Erreurs** : la génération est entourée d'un `try/except Exception`, parce
  que le package ne documente aucune exception et sera réinstallé tel quel à
  la défense. En cas d'échec, le jeu affiche un message et revient au menu
  principal.
- **Placement** sur la grille générée : Pac-Man part de la case libre la plus
  proche du centre. Les fantômes et les super-pacgums utilisent les cases
  libres les plus proches des quatre coins. Les pacgums sont tirées au hasard
  parmi les cases libres restantes.

## Implémentation

### Rendu compatible MLX

- `Screen` est un tampon de pixels hors écran, l'équivalent d'une image MLX.
  À chaque image, tout est dessiné dedans, puis il est mis une seule fois
  dans la fenêtre (`mlx_put_image_to_window`).
- `Image` charge un PNG (`mlx_png_file_to_image`) et **le redimensionne
  nous-mêmes** (plus proche voisin, facteur non entier autorisé), parce que
  `pygame.transform` n'a pas d'équivalent MLX.
- **Le texte** utilise une **police bitmap** : une planche PNG de 16×6
  caractères (ASCII 32–126, tout autre caractère est affiché `?`), découpée
  avec `Screen.draw_image_part`. `pygame.font` n'est pas utilisé. Il y a deux
  planches de couleur (blanc/bleu et jaune/orange). Une `Font` est créée par
  taille au démarrage, et elles sont regroupées par rôle dans `Fonts`.
- **Mise en page** : fenêtre fixe de 1280×768, deux panneaux HUD de 200 px,
  et le labyrinthe centré entre les deux. La taille de case est le plus grand
  entier qui tient, donc chaque labyrinthe remplit l'écran. Les sprites
  occupent **62 %** d'une case, pour ne pas sembler toucher les murs de 1 px.
- Le jeu n'utilise que les événements et la boucle principale (`mlx_hook`,
  `mlx_loop_hook`) : pas de `key.get_pressed`, pas de `pygame.draw`.

### Boucle de jeu et temps

- **60 images par seconde** fixes. Tout est compté en **images** : pas,
  chrono, mode mangeable, attentes des fantômes. La pause arrête donc tout
  sans code en plus.
- Pac-Man met 14 images par case (environ 4,3 cases par seconde). Un fantôme
  met 24 images par case au niveau 1, une image de moins à chaque niveau,
  jamais moins de 16, pour rester plus lent que Pac-Man.
- Les entités se déplacent **case par case** sur la grille logique et sont
  dessinées **entre deux cases** selon l'avancement du pas, donc le mouvement
  paraît fluide. La bouche de Pac-Man s'ouvre et se ferme une fois par case.
  Les flèches sont mémorisées, donc un virage est pris dès que le couloir le
  permet.
- **Les collisions** comparent les positions réellement dessinées, pas les
  cases logiques. Sinon, des entités pourraient se croiser sans se toucher,
  ou se toucher trop tôt.

### Fantômes

Tous les fantômes partagent une seule **recherche en largeur** (BFS, plus
court chemin dans le labyrinthe). Une sous-classe choisit seulement sa
**cible** (patron *template method*) :

| Fantôme | Cible |
|---|---|
| `Chaser` | La case de Pac-Man |
| `Ambusher` | 4 cases devant Pac-Man, dans sa direction |
| `Pincer` | Le point opposé au Chaser par rapport à Pac-Man, pour le prendre en étau |
| `Patroller` | Fait le tour des quatre coins. Poursuit Pac-Man quand il est à moins de 5 cases, et reprend sa ronde au-delà de 9 cases. Les deux seuils l'empêchent d'hésiter à la limite |

Une cible hors de la grille ou dans le « 42 » est remplacée par la case
libre la plus proche. Les fantômes **mangeables** fuient : à chaque case, ils
prennent la direction qui les éloigne le plus de Pac-Man, et ne font demi-tour
que s'il n'y a pas d'autre choix. Au début d'un niveau, ils sortent après 1,
2, 4 et 5 secondes.

### Cheat mode

Depuis **Pause → CHEAT**. Le HUD affiche **CHEAT ON** tant qu'une triche est
active.

| Triche | Effet |
|---|---|
| INVINCIBLE | Les fantômes ne peuvent pas prendre de vie (les fantômes mangeables peuvent toujours être mangés ; le chrono coûte toujours une vie) |
| FREEZE GHOSTS | Les fantômes et leurs minuteurs s'arrêtent |
| SPEED | Pac-Man est mis à jour deux fois par image. Les pacgums sont mangées dans la même boucle, donc aucune n'est sautée |
| INFINITE TIME | Le chrono du niveau s'arrête |
| +1 LIFE | Ajoute une vie (utilisable plusieurs fois) |
| SKIP LEVEL | Le niveau en cours est gagné immédiatement |

Les interrupteurs restent activés pour une nouvelle partie, mais les demandes
ponctuelles sont remises à zéro.

### Robustesse

- Aucune traceback : la config, les highscores, la génération du labyrinthe,
  la création du niveau et les images sont tous gérés. Une image manquante
  lève une `OSError` avec son chemin. Le point d'entrée l'attrape et s'arrête
  avec un message. Pendant un niveau, le jeu revient plutôt au menu principal.
- `Ctrl+C` quitte proprement. La bannière de pygame est masquée.
- Vérifié par `make lint` et `make lint-strict` (0 erreur), par des tests sur
  des configurations cassées et par des lancements automatiques sans
  fenêtre : touches au hasard pendant 60 000 images, et 30 tailles de
  labyrinthe vérifiées pour l'accessibilité des cases.

## Architecture générale du logiciel

```
pac-man.py ── ConfigParser (src/parsing.py) ── config.json
     │
     └── App (src/app.py) : fenêtre, boucle à 60 FPS, répartition des événements
          │   possède : Screen, Fonts, Highscores, Cheats, Hud
          └── StateMachine (src/state_machine.py) : le State actif
               ├── MainMenu, PauseMenu, CheatMenu      (src/menus.py)
               ├── InstructionsScreen, HighscoresScreen, EndScreen
               └── Game (src/game.py) : une partie entière, vies, score total
                    └── Level (src/level.py) : un niveau à la fois
                         ├── grille du labyrinthe ← mazegenerator.MazeGenerator
                         ├── pacgums / super-pacgums (ensembles de cases)
                         ├── PacMan                     (src/entities.py)
                         └── Ghost ×4 → Chaser, Ambusher, Pincer, Patroller
                                                         (src/ghosts.py)
```

| Module | Rôle |
|---|---|
| `pac-man.py` | Point d'entrée : vérifie les arguments, lit la config, lance `App`, attrape les erreurs fatales |
| `src/parsing.py` | `ConfigParser` : lit le JSON avec commentaires `#`, valide chaque clé avec un tableau de règles, applique les valeurs par défaut |
| `src/app.py` | `App` : crée la fenêtre et les objets partagés, fait tourner la boucle principale |
| `src/state_machine.py` | `State` (abstraite : `handle_event`, `update`, `draw`) et `StateMachine` (change l'écran actif par son nom) |
| `src/menus.py` | Tous les menus et écrans, construits sur une base commune `Menu` |
| `src/game.py` | `Game` : génère et crée chaque niveau, garde le score et les vies d'un niveau à l'autre, détecte la victoire et la défaite |
| `src/level.py` | `Level` : placement, pacgums, chrono, triches, collisions, dessin du labyrinthe |
| `src/entities.py` | `Entity` (abstraite, déplacement case par case), `PacMan`, `Ghost` (abstraite : BFS, mode mangeable, fuite, attentes, clignotement) |
| `src/ghosts.py` | Les quatre sous-classes de `Ghost`, qui choisissent seulement une cible |
| `src/render.py` | `Image`, `Screen`, `Font` : rendu au pixel, avec un équivalent MLX |
| `src/fonts.py` | `Fonts` : une police par rôle et par taille |
| `src/hud.py` | `Hud` : panneau gauche (score, meilleur score, vies), panneau droit (niveau, temps, pacgums restantes, indicateur de triche) |
| `src/highscores.py` | `Highscores` : charge, valide, insère et sauvegarde le top 10 |
| `src/cheats.py` | `Cheats` : état des interrupteurs et des demandes de triche |
| `src/constants.py`, `src/colors.py` | Fenêtre, mise en page, chemins, couleurs |

**Règles de conception** : tout est dans des classes (pas de fonction au
niveau du module), et la logique partagée est réutilisée par composition ou
par héritage. Les objets partagés (`Highscores`, `Cheats`, `Fonts`) sont
créés une seule fois et passés par référence. Le HUD lit les valeurs du jeu à
chaque image et ne les stocke pas. Les coordonnées sont en `(x, y)` partout,
et seul l'accès à la grille s'écrit `grid[y][x]`.

## Gestion de projet

Nous avons réparti le travail par domaine, pour que chacun travaille surtout
dans ses propres fichiers :

- **mben-mer** : analyse du sujet et du package de labyrinthe, parsing de la
  configuration, IA des fantômes (BFS et les quatre comportements), mécanique
  de jeu (pacgums, mode mangeable, sortie échelonnée), structure
  `Game` / `Level`, premier build PyInstaller, dépôt GitHub et Kanban.
- **badekeul** : rendu compatible MLX et mise en page, police bitmap, tous les
  menus et écrans, highscores, HUD, score et chrono du niveau, cheat mode,
  visuels des fantômes, robustesse du chargement des images, Makefile et lint.

Notre façon de travailler :

- **Dépôt GitHub** et **tableau Kanban** (Backlog / Todo / In Progress /
  Review / Done, avec des étiquettes par module).
- **Méthode** : commit en local, `git fetch`, vérification des conflits avec
  `git merge-tree`, `git pull --no-rebase`, lancement du jeu et `make lint`
  après chaque merge, puis envoi de la liste des changements à l'autre.
- **Estimation initiale** : 6 semaines à temps partiel, comparées semaine par
  semaine avec ce qui a vraiment été fait. Les principaux écarts : le
  packaging (prévu en semaine 1, fait tard), la restructuration
  `Game` / `Level` non prévue, et le temps en plus passé sur le rendu à cause
  de la contrainte MLX.
- Les bugs apparus seulement une fois nos deux parties branchées ensemble
  (dernier niveau jamais joué, points de la dernière pacgum perdus,
  accélération des fantômes sans effet, invincibilité qui empêchait de manger
  les fantômes, pacgums liées à la seed du labyrinthe) sont listés avec leurs
  corrections.

Tout est dans les dossiers de gestion de projet :

- [`gestion_de_projet_commun/`](gestion_de_projet_commun/) : planning global,
  répartition des tâches, architecture et interfaces, intégration Git et
  conflits, tests d'intégration, reste à faire.
- [`gestion_de_projet_badekeul/`](gestion_de_projet_badekeul/) et
  [`gestion_de_projet_mben-mer/`](gestion_de_projet_mben-mer/) : planning,
  choix techniques, problèmes et solutions, risques, tests d'acceptation et
  bilan personnel de chaque membre.

Ces documents sont rédigés en français.

## Ressources

### Références

- [Documentation de pygame](https://www.pygame.org/docs/) : display, image,
  event, time
- [Documentation de la MiniLibX (42 Docs)](https://harm-smits.github.io/42docs/libs/minilibx) :
  pour vérifier que chaque fonction pygame utilisée a un équivalent MLX
- [The Pac-Man Dossier, Jamey Pittman](https://pacman.holenet.info/) : règles
  du jeu original, comportement des fantômes, durées
- [Understanding Pac-Man Ghost Behavior, Chad Birch (GameInternals)](https://gameinternals.com/understanding-pac-man-ghost-behavior) :
  cibles de poursuite, d'embuscade et de tenaille
- [Parcours en largeur (Wikipédia)](https://fr.wikipedia.org/wiki/Algorithme_de_parcours_en_largeur)
- [Documentation de Python](https://docs.python.org/3/) : `json`, `abc`,
  `random`, `pathlib`, `collections.deque`
- [Manuel de PyInstaller](https://pyinstaller.org/en/stable/) : fichiers spec,
  données embarquées, `sys._MEIPASS`
- [Documentation de uv](https://docs.astral.sh/uv/), [mypy](https://mypy.readthedocs.io/),
  [flake8](https://flake8.pycqa.org/)
- README et interface du package A-Maze-ing attribué (`mazegenerator` 2.1.0)

### Usage de l'IA

Nous avons tous les deux utilisé un assistant IA (Claude), en suivant les
règles du sujet : tout code qu'il a produit a été lu, testé et retravaillé
jusqu'à ce que nous puissions l'expliquer.

- **Compréhension et organisation** : explication du sujet et de concepts
  (BFS, *template method*, hystérésis, équivalents MLX), estimation de la
  charge de travail, analyse des risques.
- **Relecture et débogage** : lecture de notre code, recherche de bugs
  (plusieurs des bugs listés dans les dossiers de gestion de projet ont été
  trouvés ainsi), et correction des erreurs flake8 et mypy.
- **Code écrit à notre demande**, puis relu :
  - *partie de mben-mer* : correction des cibles invalides des fantômes,
    collisions basées sur les positions dessinées, chargement des niveaux,
    réécriture du parsing, mode mangeable dans `Ghost`, le `Patroller`.
  - *partie de badekeul* : docstrings, une partie du HUD et du menu de
    triche, chargement des images sans plantage, le Makefile.
- **Images** : les fonds des menus, les panneaux du HUD, l'écran
  d'instructions, les cases à cocher et les planches de police en couleur ont
  été faits avec Claude Design, sur des coordonnées de cadres que nous avons
  choisies pour que le code puisse écrire dedans. Les sprites des fantômes
  blancs et atténués ont été générés par un script (échange de couleurs,
  couleurs × 0,45).
- **Non délégué** : la conception générale, les décisions de gameplay (règle
  du chrono, triches, mise en page, règles des highscores) et le choix final
  entre les solutions proposées.
