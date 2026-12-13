# Risk analysis

| Risk | Probability | Impact | Mitigation | Status |
|---|---|---|---|---|
| pygame function with no MLX equivalent rejected at the review | High | High | Every function checked, rendering by copying pixels, bitmap font | Handled |
| Maze package from another group faulty | Medium | High | Full analysis of the package, `try/except`, size validation in the parser | Handled |
| Traceback during the defense (config changed) | High | High | Tests on a series of broken configs | Handled |
| Maze too large for the screen | Medium | High | Minimum cell of 26 px, sizes limited to 28 in the parser, `ValueError` caught (back to the menu) | Handled |
| Highscore file missing or corrupted | Medium | Medium | Missing file = empty list; invalid JSON = message + empty list; invalid entry skipped; failed save = message | Handled |
| Missing or damaged image | Low | High | `OSError` with the path, message and clean exit, no traceback | Handled |
| Points or lives lost between two levels | Medium | Medium | Score and lives copied after each level update | Handled |
| AZERTY keyboard at the review | High | Low | Arrows + WASD + ZQSD, AZERTY digits recognised for the name | Handled |
| Game too hard | Medium | Low | Staggered ghost release, patroller, harmless waiting ghosts, ghosts always slower than Pac-Man | Handled |
| Git conflicts when working as a pair | High | Medium | Separate files, `git merge-tree` before each merge, merge rather than rebase | Conflicts met and resolved |
| mypy errors piling up at the end of the project | Medium | Medium | `make lint` before each push | Handled (0 errors since 1 Dec.) |
| Packaged game that cannot start with a double-click | High | High | `config.json` next to the executable when there is no argument | Handled |
| Highscores lost in the packaged game | High | Medium | File placed next to the executable | Handled |
| Package built on macOS while the reviewer uses Linux | High | High | `make package` on a Linux machine at school | Handled |
| Having to explain code written with AI | Medium | High | Every part read again, docstrings everywhere, cross-review | In progress |

## Findings about the `mazegenerator` package (mben-mer)

- The package README is wrong: the size is given with
  `size=(width, height)`, not `width=` / `height=`.
- Walls are bit-encoded (north 1, east 2, south 4, west 8); cells equal to 15
  form the "42" pattern and cannot be reached.
- The package resets Python's **global** random generator at each
  generation.
- It crashes (`IndexError`) for a zero or negative size, and returns a wrong
  grid for `(1, 1)`, without raising an error.
- It prints messages in the terminal below 14×10.
