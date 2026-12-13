# Remaining work before submission

## Packaging (chapter VII)

- [x] Double-click launch: without an argument, the packaged game uses the
      `config.json` next to the executable (`python3 pac-man.py
      config.json` is unchanged for the review).
- [x] Highscores next to the executable (`sys.executable`), not in
      PyInstaller's temporary folder.
- [x] Small instructions file shipped with the game (controls, options,
      configuration).
- [x] `package` rule in the `Makefile` (`uv run pyinstaller pacman.spec`).
- [x] One build per system (macOS and Linux).
- [x] Unlisted or private itch.io page, free game:
      [razatlab1.itch.io/pac-man-42](https://razatlab1.itch.io/pac-man-42)
      (password: `pacman42`).

## README (chapter IX)

- [x] Description, Instructions, Resources (with the use of AI).
- [x] Configuration: each key, default value, bounds, `#` comments.
- [x] Highscore, Maze Generation, Implementation, Architecture.
- [x] Project Management, with a link to this folder.

## Before submission

- [x] Clear the test scores from `highscore.json` (removed from the
      repository, ignored by git).
- [x] Delete `to_do.txt` or move it here.
- [x] A single project management folder (personal folders merged here).
- [x] Docstrings and project management in English.
- [ ] Cross-review: each member can explain the other's code.
