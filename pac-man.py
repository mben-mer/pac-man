"""Entry point of the game: python3 pac-man.py config.json.

Checks that there is exactly one argument (the configuration file),
reads the configuration, then opens the game window.

Packaged game (PyInstaller) started without an argument, for example
with a double-click: the config.json next to the executable is used.
"""
import sys
from pathlib import Path

from src.app import App
from src.parsing import ConfigParser

import pygame


if __name__ == "__main__":
    packaged = getattr(sys, "frozen", False)
    if packaged and len(sys.argv) == 1:
        # double-click: config.json next to the executable
        config_file = str(Path(sys.executable).parent / "config.json")
    elif len(sys.argv) != 2:
        print("Usage: python3 pac-man.py config.json (exactly one argument)",
              file=sys.stderr)
        sys.exit(1)
    else:
        config_file = sys.argv[1]
    config = ConfigParser(config_file)
    try:
        window = App(config.dico_game)
        window.run()
    except OSError as e:
        print(f"Error: {e}", file=sys.stderr)
        pygame.quit()
        sys.exit(1)
    except KeyboardInterrupt:
        pygame.quit()
        sys.exit(0)
