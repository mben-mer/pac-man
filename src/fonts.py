"""Fonts of the game: created once, then shared by the screens."""
from .constants import FONT_WHITE_FILE, FONT_YELLOW_FILE
from .render import Font


class Fonts:
    """Groups all the fonts of the game, named after their role.

    Each Font loads and scales up its sheet when created, which is slow:
    this object is therefore created once (in App, after pygame.init())
    and passed to the screens that write text.

    White (shaded with blue) is for normal text, yellow (shaded with
    orange) for what should stand out, like in the menu images.
    """

    def __init__(self) -> None:
        """Loads the fonts used by the screens of the game.

        Scale 2 gives 32-pixel letters (full-screen screens: highscores,
        end of game), scale 1 gives 16-pixel letters (HUD, whose panels
        are only HUD_PANEL_WIDTH wide).
        """
        self.text = Font(FONT_WHITE_FILE, 2)
        self.highlight = Font(FONT_YELLOW_FILE, 2)
        self.small_text = Font(FONT_WHITE_FILE, 1)
        self.small_highlight = Font(FONT_YELLOW_FILE, 1)
