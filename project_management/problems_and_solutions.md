# Problems and solutions

## Ghosts and configuration (mben-mer)

### Swapped coordinates

`is_open` unpacked the keys of `WALLS` as `(dy, dx)` while they are `(dx, dy)`,
and the BFS mixed `(x, y)` and `(y, x)`. The ghosts moved inconsistently,
without crashing.
**Solution**: a single `(x, y)` convention everywhere; only grid access is
written `grid[y][x]`. Tested on a non-square grid.

### Ghost crashes on its target

`IndexError` when the ghost was already on Pac-Man (path of a single item),
`KeyError` when the target was unreachable.
**Solution**: three explicit cases in `choose_step` (no path, already there,
normal case) and an empty list returned by the BFS.

### Wrong collisions

The game stopped with no visible contact, or the entities went through each
other.
**Solution**: compare the positions actually drawn (`screen_pos`, `touches`),
with an adjustable threshold.

### Configs that crashed

A file containing `42` or `[1, 2]` caused a traceback, and the code went on
after a read error (`UnboundLocalError`).
**Solution**: data emptied at the start and filled only on success, `return`
in each error case, "using default configuration" message.

## Rendering and interface (badekeul)

### Forbidden pygame functions

Many handy pygame functions (`transform.scale`, `font`, `draw.rect`,
`key.get_pressed`…) have no equivalent in the MiniLibX, and the subject
forbids them.
**Solution**: a rendering layer that only copies pixels (`Image`, `Screen`),
resizing written by hand and a bitmap font. Each new pygame function is
checked before it is used.

### Maze size jumping suddenly

With integer-factor scaling, a 15×15 maze was shown at 390 px while a 14×14
one was 728 px.
**Solution**: freely computed cell size (`(area - 1) // number of cells`; the
`- 1` keeps room for the last wall), sprites resized to 62 % of the cell.

### Sprites stuck to the walls

The 16×16 sprites have no transparent border: at 89 % of the cell, they
seemed to touch the walls.
**Solution**: ratio lowered to 62 %, and a minimum cell size so that a sprite
is never shrunk under 16 px.

### Slow font loading

Resizing the character sheet at each display slowed the menus down.
**Solution**: one `Font` created per size at start-up, shared by all the
screens through `Fonts`.

## Bugs found when connecting our two parts

These bugs only showed up once the code of both members was put together.

### Last level never played

The win was declared one level too early (`len(...) - 1`), then the game
tried to load a level that did not exist (missing `return`).
**Solution**: win when `index >= len(levels)` followed by a `return`, and
`if not self.load_level(): return`.

### Points of the last pac-gum lost

The level score was copied into the game before the level update: when the
last pac-gum was eaten, the level ended and its points were never counted.
**Solution**: `Game` copies the score and the lives right after
`level.update()`.

### Invincible versus edible ghosts

With the invincible cheat, edible ghosts could no longer be eaten: the
invincibility test short-circuited the whole contact.
**Solution**: invincibility only blocks losing a life
(`elif not self.cheats.invincible`).

### Ghost speed-up with no effect

The speed-up per level was applied to the ghosts of the level that was
ending, which were then replaced: it had no effect.
**Solution**: `increase_difficulty(index)` called on the new ghosts in
`Level.__init__`, starting again from the class value so that it does not add
up.

### Pac-gums always in the same place

The maze generator calls `random.seed`: with the global `random` module, the
pac-gums depended on the maze seed.
**Solution**: a `random.Random()` instance owned by the level.

### Default maze too large for the screen

The parser bounds allowed sizes that the rendering could not display.
**Solution**: bounds brought down to 14..28, and progressive default levels
from 14×10 to 17×17.

## Packaging

### Images not found in the executable (mben-mer)

Started from another folder, the PyInstaller executable looked for
`assets/menu/header_main.png` in the current folder.
**Solution**: paths built from an absolute base folder (`sys._MEIPASS` in the
executable, the project root otherwise).

### Packaged game impossible to start with a double-click (badekeul)

`pac-man.py` requires an argument, which a double-click does not give: the
game printed the usage message and closed.
**Solution**: packaged game without an argument reads the `config.json` next
to the executable (`sys.executable`).

### Highscores lost at each launch of the package (badekeul)

The file was in `_MEIPASS`, a temporary folder created again at each launch.
**Solution**: a separate data folder (`DATA_DIR`), next to the executable, for
the files written by the game.

## Git conflicts

| Date | Conflict | Resolution |
|---|---|---|
| 17 – 18 Nov. | Project restructuring: the entry point moved from `src/app.py` to `pac-man.py` while `src/app.py` had been changed on the other side | New version kept, changes carried over, game run again, teammate informed |
| 18 Nov., 27 Nov., 1 Dec. | Large merges ("Merge branch 'main'" commits) after changes on both sides to `config.json`, `game.py`, `level.py`, `entities.py` | Checked with `git merge-tree`, merged, game run again, teammate informed |

**Lesson**: one branch per large change would have avoided most of these
conflicts.
