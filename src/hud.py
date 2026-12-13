"""In-game HUD: two side panels with the player's information."""
from typing import TYPE_CHECKING

from .constants import HUD_PANEL_WIDTH, MENU_DIR, PACMAN_DIR, SCREEN_WIDTH
from .fonts import Fonts
from .highscores import Highscores
from .render import Image, Screen
from .cheats import Cheats
if TYPE_CHECKING:
    from .game import Game

HUD_LEFT_FILE = f"{MENU_DIR}/hud_left.png"
HUD_RIGHT_FILE = f"{MENU_DIR}/hud_right.png"
LIFE_ICON_FILE = f"{PACMAN_DIR}-right/2.png"

# horizontal centre of each panel (pixels)
LEFT_CENTER_X = HUD_PANEL_WIDTH // 2
RIGHT_CENTER_X = SCREEN_WIDTH - HUD_PANEL_WIDTH // 2

# top of each value, 16 px under the bottom of its label in the image (px)
# left panel
SCORE_Y = 72
HIGHSCORE_Y = 168
LIVES_Y = 264
# right panel
LEVEL_Y = 72
TIME_Y = 168
PACGUMS_Y = 264
SUPER_Y = 296
CHEAT_Y = 704

# life icons: 4 fit in the 152 usable pixels of the panel
LIFE_ICON_SIZE = 24
LIFE_ICON_GAP = 8
MAX_LIFE_ICONS = 4


class Hud:
    """HUD shown during the game, in the two side panels.

    The backgrounds (frame and labels) are fixed images; only the values
    are written by the code, in the areas left empty. The HUD does not
    keep the game: it reads its values again at each draw(), so they
    are always up to date.
    """

    def __init__(self, fonts: Fonts,
                 highscores: Highscores,
                 cheats: Cheats) -> None:
        """Loads the HUD images once.

        Args:
            fonts: fonts of the game (the HUD writes in the small font).
            highscores: best scores, to show the record.
            cheats: state of the cheat mode, to show "CHEAT ON".
        """
        self.fonts: Fonts = fonts
        self.highscores: Highscores = highscores
        self.cheats = cheats
        self.left_panel: Image = Image(HUD_LEFT_FILE)
        self.right_panel: Image = Image(HUD_RIGHT_FILE)
        self.life_icon: Image = Image(LIFE_ICON_FILE,
                                      (LIFE_ICON_SIZE, LIFE_ICON_SIZE))

    def _draw_centered(self, screen: Screen, text: str,
                       center_x: int, y: int) -> None:
        """Writes a text in the small font, centred horizontally.

        Args:
            screen: screen (pixel buffer) to draw on.
            text: text to write.
            center_x: x of the centre of the text (pixels).
            y: y of the top of the text (pixels).
        """
        text_width = self.fonts.small_text.text_width(text)
        x = center_x - (text_width // 2)
        self.fonts.small_text.draw_text(screen, text, x, y)

    def _draw_lives(self, screen: Screen, lives: int) -> None:
        """Draws one icon per life, in a centred row in the left panel.

        At most MAX_LIFE_ICONS icons, so as not to overflow the frame;
        above that, one icon followed by "xN".

        Args:
            screen: screen (pixel buffer) to draw on.
            lives: lives left to the player.
        """
        if lives <= MAX_LIFE_ICONS:
            width = lives * LIFE_ICON_SIZE + (lives - 1) * LIFE_ICON_GAP
            start_x = LEFT_CENTER_X - width // 2
            for i in range(lives):
                x = start_x + i * (LIFE_ICON_SIZE + LIFE_ICON_GAP)
                screen.draw_image(self.life_icon, x, LIVES_Y)
        else:
            text = f"x{lives}"
            text_width = self.fonts.small_highlight.text_width(text)
            total_width = LIFE_ICON_SIZE + LIFE_ICON_GAP + text_width
            icon_x = LEFT_CENTER_X - total_width // 2
            text_x = icon_x + LIFE_ICON_SIZE + LIFE_ICON_GAP
            text_y = (LIVES_Y +
                      (LIFE_ICON_SIZE - self.fonts.small_highlight.cell) // 2)
            screen.draw_image(self.life_icon, icon_x, LIVES_Y)
            self.fonts.small_highlight.draw_text(screen, text, text_x, text_y)

    def _best_score(self) -> int:
        """Returns the best saved score.

        Entries are sorted from the highest to the lowest score, so the
        record is the first one.

        Returns:
            The best score, or 0 if there is no score yet.
        """
        if not self.highscores.entries:
            return 0
        return self.highscores.entries[0][1]

    def draw(self, screen: Screen, game: "Game") -> None:
        """Draws the two panels, then the values of the game.

        On the left the score, the record and the lives; on the right
        the level ("current level/number of levels"), the time left
        (m:ss), the pac-gums left, and "CHEAT ON" if at least one cheat
        toggle is on. The score shown is capped at MAX_SCORE, like on
        the end screen and in the ranking.

        Args:
            screen: screen (pixel buffer) to draw on.
            game: current game, whose values are read and shown.
        """
        assert game.level is not None
        screen.draw_image(self.left_panel, 0, 0)
        screen.draw_image(self.right_panel, screen.width - HUD_PANEL_WIDTH, 0)
        best_score = str(self._best_score())
        score = min(game.score, self.highscores.MAX_SCORE)
        levels_text = f"{game.index + 1}/{len(game.levels)}"
        seconds = game.level.time_left()
        time_text = f"{seconds // 60}:{seconds % 60:02d}"
        self._draw_centered(screen, best_score, LEFT_CENTER_X, HIGHSCORE_Y)
        self._draw_lives(screen, game.lives)
        self._draw_centered(screen, levels_text, RIGHT_CENTER_X, LEVEL_Y)
        self._draw_centered(screen, str(score), LEFT_CENTER_X, SCORE_Y)
        self._draw_centered(screen, str(len(game.level.gum)),
                            RIGHT_CENTER_X, PACGUMS_Y)
        self._draw_centered(screen, time_text, RIGHT_CENTER_X, TIME_Y)
        if self.cheats.any_active():
            self._draw_centered(screen, "CHEAT ON", RIGHT_CENTER_X, CHEAT_Y)
