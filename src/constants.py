"""Constants shared by several modules of the game."""
import math
import sys
from pathlib import Path


SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 768
FPS = 60

# original size of the sprites (pixels, square)
SPRITE_SIZE = 16
# share of a cell taken by a sprite (sprite width / cell width)
SPRITE_CELL_RATIO = 0.62
# width of one HUD panel, one on the left and one on the right (pixels)
HUD_PANEL_WIDTH = 200
# space between the maze and the panels / edges (pixels)
MAZE_MARGIN = 16

# area available to draw the maze (pixels)
MAZE_AREA_WIDTH = SCREEN_WIDTH - 2 * HUD_PANEL_WIDTH - 2 * MAZE_MARGIN
MAZE_AREA_HEIGHT = SCREEN_HEIGHT - 2 * MAZE_MARGIN

# smallest cell allowed:
#          below it, the sprite would be shrunk under SPRITE_SIZE (pixels)
MIN_CELL_SIZE = math.ceil(SPRITE_SIZE / SPRITE_CELL_RATIO)

# project root (when started with python3 pac-man.py)
PROJECT_DIR = Path(__file__).resolve().parent.parent
# folder of the game files, read only: PyInstaller's temporary folder in
# the executable (created again at each launch), the project root
# otherwise
BASE_DIR = Path(getattr(sys, "_MEIPASS", PROJECT_DIR))
# folder of the files written by the game: next to the executable, so
# that they are kept between launches, the project root otherwise
DATA_DIR = (Path(sys.executable).resolve().parent
            if getattr(sys, "frozen", False) else PROJECT_DIR)
ASSETS_DIR = str(BASE_DIR / "assets")
MENU_DIR = f"{ASSETS_DIR}/menu"
FONT_FILE = f"{ASSETS_DIR}/other/font.png"
FONT_WHITE_FILE = f"{ASSETS_DIR}/other/font_white.png"
FONT_YELLOW_FILE = f"{ASSETS_DIR}/other/font_yellow.png"
GHOSTS_DIR = f"{ASSETS_DIR}/ghosts"
BLUE_GHOST = f"{ASSETS_DIR}/ghosts/blue_ghost.png"
WHITE_GHOST = f"{ASSETS_DIR}/ghosts/white_ghost.png"
PACMAN_DIR = f"{ASSETS_DIR}/pacman"
PACGUM_DIR = f"{ASSETS_DIR}/other/dot.png"
SPACGUM_DIR = f"{ASSETS_DIR}/other/strawberry.png"
HIGHSCORE_FILE = str(DATA_DIR / "highscore.json")
