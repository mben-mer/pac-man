"""Point d'entrée du jeu : python3 pac-man.py config.json.

Vérifie qu'il y a exactement un argument (le fichier de configuration),
lit la configuration, puis lance la fenêtre du jeu.

Jeu packagé (PyInstaller) lancé sans argument, par exemple par un
double-clic : le config.json placé à côté de l'exécutable est utilisé.
"""
import sys
from pathlib import Path

from src.app import App
from src.parsing import ConfigParser

import pygame


if __name__ == "__main__":
    packaged = getattr(sys, "frozen", False)
    if packaged and len(sys.argv) == 1:
        # double-clic : config.json à côté de l'exécutable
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
