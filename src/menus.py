"""Menus and screens outside the game: main, pause, instructions,
highscores, end of game and cheats."""
import pygame

from .state_machine import State, StateMachine
from .render import Screen, Image, Font
from .constants import MENU_DIR, FPS
from .game import Game
from .highscores import Highscores
from .fonts import Fonts
from .cheats import Cheats

# fixed sizes in pixels (the widths come from the images themselves)
HEADER_HEIGHT = 120
BUTTON_HEIGHT = 64
MARGIN_Y = 64
GAP = 48
SCORES_AREA_X = 252
SCORES_AREA_Y = 152
SCORES_AREA_WIDTH = 776
SCORES_AREA_HEIGHT = 496
END_SCORE_Y = 175
END_SCORE_HEIGHT = 66
END_NAME_X = 412
END_NAME_Y = 262
END_NAME_WIDTH = 456
END_NAME_HEIGHT = 56
END_TOP_X = 412
END_TOP_Y = 362
END_TOP_WIDTH = 456
END_TOP_HEIGHT = 296
CHEAT_MARGIN_X = 48
CHECKBOX_SIZE = 32


class Menu(State):
    """Generic menu: a header and a column of buttons.

    Subclasses define OPTIONS, HEADER_FILE and on_select(). Images are
    read from MENU_DIR: HEADER_FILE for the header, <option>.png and
    <option>_selected.png for each button.
    """

    OPTIONS: tuple[str, ...] = ()
    HEADER_FILE: str

    def __init__(self, state_machine: StateMachine) -> None:
        """Loads the images of the menu and selects the first button.

        The images are loaded only once here, not at every frame.

        Args:
            state_machine: state machine that owns this menu.
        """
        super().__init__(state_machine)
        self.select: int = 0
        self.header: Image = Image(f"{MENU_DIR}/{self.HEADER_FILE}")
        self.buttons = [Image(f"{MENU_DIR}/{option}.png")
                        for option in self.OPTIONS]
        self.buttons_selected = [Image(f"{MENU_DIR}/{option}_selected.png")
                                 for option in self.OPTIONS]

    def on_enter(self) -> None:
        """Selects the first button again each time the menu opens."""
        self.select = 0

    def on_select(self, option: str) -> None:
        """Action to do when a button is confirmed, to override.

        Args:
            option: name of the confirmed button, taken from OPTIONS.
        """
        pass

    def handle_event(self, event: pygame.event.Event) -> None:
        """Moves between the buttons (up/down, W/S, Z) and confirms
        (Space, Enter).

        Args:
            event: event received by the main loop.
        """
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_DOWN or event.key == pygame.K_s:
                self.select = (self.select + 1) % len(self.OPTIONS)
            elif (event.key == pygame.K_UP or event.key == pygame.K_w
                    or event.key == pygame.K_z):
                self.select = (self.select - 1) % len(self.OPTIONS)
            elif event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                self.on_select(self.OPTIONS[self.select])

    def draw(self, screen: Screen) -> None:
        """Draws the menu with fixed sizes, centred horizontally.

        The header at the top, the buttons in a column below it (the
        selected button with its _selected image).

        Args:
            screen: screen (pixel buffer) to draw on.
        """
        header_x = (screen.width - self.header.width) // 2
        header_y = MARGIN_Y
        first_button_y = header_y + HEADER_HEIGHT + GAP
        step_y = BUTTON_HEIGHT + GAP
        screen.draw_image(self.header, header_x, header_y)
        for i in range(len(self.OPTIONS)):
            button_y = first_button_y + i * step_y
            image = (self.buttons_selected[i]
                     if i == self.select else self.buttons[i])
            button_x = (screen.width - image.width) // 2
            screen.draw_image(image, button_x, button_y)


class MainMenu(Menu):
    """Main menu: play, see the scores, read the instructions or quit.
    """

    OPTIONS = ("play", "scores", "instructions", "quit")
    HEADER_FILE = "header_main.png"

    def __init__(self, state_machine: StateMachine, game: Game) -> None:
        """Prepares the menu and keeps the game to start.

        Args:
            state_machine: state machine that owns this menu.
            game: the game, reset by new_game() when playing.
        """
        super().__init__(state_machine)
        self.game = game

    def on_select(self, option: str) -> None:
        """Starts a game, shows the scores or the instructions, or quits.

        The game only starts if its first level could be created.

        Args:
            option: name of the confirmed button.
        """
        if option == "play":
            if self.game.new_game():
                self.state_machine.change("game")
        elif option == "scores":
            self.state_machine.change("highscores")
        elif option == "instructions":
            self.state_machine.change("instructions")
        elif option == "quit":
            self.state_machine.running = False


class PauseMenu(Menu):
    """Pause menu: resume, cheat, go back to the main menu or quit."""

    OPTIONS = ("resume", "cheat", "main_menu", "quit")
    HEADER_FILE = "header_pause.png"

    def on_select(self, option: str) -> None:
        """Resumes the game, opens the cheat menu, goes back to the main
        menu or quits the program.

        Args:
            option: name of the confirmed button.
        """
        if option == "resume":
            self.state_machine.change("game")
        elif option == "cheat":
            self.state_machine.change("cheat_menu")
        elif option == "main_menu":
            self.state_machine.change("main_menu")
        elif option == "quit":
            self.state_machine.running = False

    def handle_event(self, event: pygame.event.Event) -> None:
        """Resumes the game on Esc, otherwise lets Menu handle the key.

        Esc does the same as the "resume" button, since Esc goes back to
        the previous screen everywhere else; the other keys (arrows,
        Enter) are passed on to Menu.handle_event.

        Args:
            event: event received by the main loop.
        """
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                self.state_machine.change("game")
            else:
                super().handle_event(event)


class InstructionsScreen(State):
    """Instructions screen: a full-screen image, Esc to go back."""

    def __init__(self, state_machine: StateMachine) -> None:
        """Loads the instructions image once.

        Args:
            state_machine: state machine that owns this screen.
        """
        super().__init__(state_machine)
        self.instructions_image: Image = Image(f"{MENU_DIR}/how_to_play.png")

    def handle_event(self, event: pygame.event.Event) -> None:
        """Goes back to the main menu when Esc is pressed.

        Args:
            event: event received by the main loop.
        """
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                self.state_machine.change("main_menu")

    def draw(self, screen: Screen) -> None:
        """Draws the instructions image over the whole screen.

        Args:
            screen: screen (pixel buffer) to draw on.
        """
        screen.draw_image(self.instructions_image, 0, 0)


class _ScoresTable:
    """Highscore ranking (rank, name, score) drawn in a rectangle.

    Used by HighscoresScreen (large) and EndScreen (small): only the
    rectangle and the fonts change. Internal to this module (prefix _).
    """

    def __init__(self, highscores: Highscores,
                 font: Font, first_font: Font,
                 x: int, y: int, width: int, height: int) -> None:
        """Keeps the ranking to show, the fonts and the rectangle.

        Args:
            highscores: shared ranking (the same object as in App), so
                always up to date.
            font: font of the rows.
            first_font: font of the first row, which stands out.
            x: left edge of the rectangle, in pixels.
            y: top edge of the rectangle, in pixels.
            width: width of the rectangle, in pixels.
            height: height of the rectangle, in pixels.
        """
        self.highscores = highscores
        self.font = font
        self.first_font = first_font
        self.x = x
        self.y = y
        self.width = width
        self.height = height

    def draw(self, screen: Screen) -> None:
        """Draws one row per entry, centred in its band of the rectangle.

        The font is monospaced: padding each column with spaces (rank on
        the right, name on the left, score on the right) gives rows of
        the same length, so the columns are aligned.

        Args:
            screen: screen (pixel buffer) to draw on.
        """
        cell = self.font.cell
        line_height = self.height // self.highscores.MAX_ENTRIES
        score_width = len(str(self.highscores.MAX_SCORE))
        name_width = self.highscores.NAME_MAX_LENGTH
        for i, entry in enumerate(self.highscores.entries):
            name = entry[0]
            score = entry[1]
            text = f"{i + 1:>2}.{name:<{name_width}}  {score:>{score_width}}"
            text_width = self.font.text_width(text)
            x = self.x + (self.width - text_width) // 2
            y = self.y + i * line_height + (line_height - cell) // 2
            if i == 0:
                self.first_font.draw_text(screen, text, x, y)
            else:
                self.font.draw_text(screen, text, x, y)


class HighscoresScreen(State):
    """Highscores screen: the top 10 in a frame, Esc to go back."""

    def __init__(self, state_machine: StateMachine,
                 fonts: Fonts,
                 highscores: Highscores) -> None:
        """Prepares the table and loads the background image once.

        Args:
            state_machine: state machine that owns this screen.
            fonts: fonts of the game, created in App.
            highscores: shared ranking, created in App.
        """
        super().__init__(state_machine)
        self.fonts: Fonts = fonts
        self.highscores: Highscores = highscores
        self.scores_table = _ScoresTable(highscores,
                                         fonts.text, fonts.highlight,
                                         SCORES_AREA_X, SCORES_AREA_Y,
                                         SCORES_AREA_WIDTH, SCORES_AREA_HEIGHT)
        self.background: Image = Image(f"{MENU_DIR}/highscores_background.png")

    def handle_event(self, event: pygame.event.Event) -> None:
        """Goes back to the main menu when Esc is pressed.

        Args:
            event: event received by the main loop.
        """
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                self.state_machine.change("main_menu")

    def draw(self, screen: Screen) -> None:
        """Draws the background, then the ranking (or "No scores yet").

        Args:
            screen: screen (pixel buffer) to draw on.
        """
        screen.draw_image(self.background, 0, 0)
        cell = self.fonts.text.cell
        if not self.highscores.entries:
            no_scores = "No scores yet"
            text_width = self.fonts.highlight.text_width(no_scores)
            x = SCORES_AREA_X + (SCORES_AREA_WIDTH - text_width) // 2
            y = SCORES_AREA_Y + (SCORES_AREA_HEIGHT - cell) // 2
            self.fonts.highlight.draw_text(screen, no_scores, x, y)
        self.scores_table.draw(screen)


class EndScreen(State):
    """End of game screen: result, final score and name entry.

    The background depends on victory or defeat. The player types a
    name (letters, digits, spaces), Enter saves it in the top 10, Esc
    goes back to the menu without saving. The top 10 is shown small.
    """

    CURSOR_BLINK = FPS // 2   # frames between two changes of the cursor

    def __init__(self, state_machine: StateMachine,
                 fonts: Fonts,
                 highscores: Highscores) -> None:
        """Prepares the screen and loads the two backgrounds once.

        Args:
            state_machine: state machine that owns this screen.
            fonts: fonts of the game, created in App.
            highscores: shared ranking, created in App.
        """
        super().__init__(state_machine)
        self.fonts: Fonts = fonts
        self.highscores: Highscores = highscores
        self.scores_table = _ScoresTable(highscores,
                                         fonts.small_text,
                                         fonts.small_highlight,
                                         END_TOP_X, END_TOP_Y,
                                         END_TOP_WIDTH, END_TOP_HEIGHT)
        self.win_background: Image = Image(f"{MENU_DIR}/game_won.png")
        self.lose_background: Image = Image(f"{MENU_DIR}/game_over.png")
        self.won: bool = False
        self.score: int = 0
        self.name: str = ""
        self.frame = 0

    def on_enter(self) -> None:
        """Clears the name and restarts the cursor as visible."""
        self.name = ""
        self.frame = 0

    def set_result(self, won: bool, score: int) -> None:
        """Keeps the result of the game to show.

        Call it BEFORE state_machine.change("end_screen"), otherwise the
        screen shows the result of the previous game. The score is capped
        at MAX_SCORE, as it will be in the ranking.

        Args:
            won: True if the game is won, False if it is lost.
            score: final score of the game.
        """
        self.won = won
        self.score = min(score, self.highscores.MAX_SCORE)

    def handle_event(self, event: pygame.event.Event) -> None:
        """Handles typing the name on the keyboard.

        A letter, a digit or a space is added (upper case with Shift) as
        long as the name is shorter than NAME_MAX_LENGTH: for these keys,
        the key code is the ASCII code of the character. Backspace
        erases, Enter saves if the name is valid, Esc goes back to the
        menu without saving.

        Args:
            event: event received by the main loop.
        """
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                self.state_machine.change("main_menu")
            elif event.key == pygame.K_RETURN:
                if self.highscores.is_valid_name(self.name):
                    self.highscores.add(self.name, self.score)
                    self.highscores.save()
                    self.state_machine.change("main_menu")
            elif event.key == pygame.K_BACKSPACE:
                self.name = self.name[:-1]
            elif (pygame.K_a <= event.key <= pygame.K_z
                    or pygame.K_0 <= event.key <= pygame.K_9
                    or event.key == pygame.K_SPACE):
                if len(self.name) < self.highscores.NAME_MAX_LENGTH:
                    if event.mod & pygame.KMOD_SHIFT:
                        self.name += chr(event.key).upper()
                    else:
                        self.name += chr(event.key)

    def update(self) -> None:
        """Counts the frames, to make the cursor blink."""
        self.frame += 1

    def draw(self, screen: Screen) -> None:
        """Draws the background, the score, the name with its cursor and
        the top 10.

        The name is centred as if it always had its cursor, so that it
        does not move when the cursor blinks.

        Args:
            screen: screen (pixel buffer) to draw on.
        """
        cursor_visible = (self.frame // self.CURSOR_BLINK) % 2 == 0
        if not self.won:
            screen.draw_image(self.lose_background, 0, 0)
        else:
            screen.draw_image(self.win_background, 0, 0)
        cell = self.fonts.text.cell
        score_text = f"SCORE:{self.score}"
        score_width = self.fonts.highlight.text_width(score_text)
        name_width = self.fonts.text.text_width(self.name + "_")
        score_x = (screen.width - score_width) // 2
        score_y = END_SCORE_Y + (END_SCORE_HEIGHT - cell) // 2
        name_x = END_NAME_X + (END_NAME_WIDTH - name_width) // 2
        name_y = END_NAME_Y + (END_NAME_HEIGHT - cell) // 2
        self.fonts.highlight.draw_text(screen, score_text, score_x, score_y)
        self.fonts.text.draw_text(screen, self.name, name_x, name_y)
        if cursor_visible:
            cursor_x = name_x + self.fonts.text.text_width(self.name)
            self.fonts.text.draw_text(screen, "_", cursor_x, name_y)
        self.scores_table.draw(screen)


class CheatMenu(State):
    """Cheat menu, opened from the pause: one row per cheat.

    The toggles (and SKIP LEVEL, which can be cancelled) have a
    checkbox; +1 LIFE shows the number of lives requested. The selected
    row is written in yellow, whatever the state of the cheat. The menu
    only changes Cheats: the game applies the effects when it resumes.
    """

    OPTIONS = ("INVINCIBLE",
               "FREEZE GHOSTS",
               "SPEED",
               "INFINITE TIME",
               "+1 LIFE",
               "SKIP LEVEL")

    def __init__(self, state_machine: StateMachine,
                 fonts: Fonts,
                 cheats: Cheats) -> None:
        """Loads the background and the two checkbox images once.

        Args:
            state_machine: state machine that owns this menu.
            fonts: fonts of the game, created in App.
            cheats: state of the cheat mode, shared with the HUD and the
                game.
        """
        super().__init__(state_machine)
        self.fonts: Fonts = fonts
        self.cheats: Cheats = cheats
        self.background: Image = Image(f"{MENU_DIR}/cheats_background.png")
        self.checkbox_on: Image = Image(f"{MENU_DIR}/checkbox_on.png")
        self.checkbox_off: Image = Image(f"{MENU_DIR}/checkbox_off.png")
        self.select: int = 0

    def _is_active(self, option: str) -> bool | None:
        """Returns the state of the checkbox of an option.

        Args:
            option: name of the option, taken from OPTIONS.

        Returns:
            True or False for an option with a checkbox (checked or
            not), None for an option without a checkbox (+1 LIFE).
        """
        if option == "INVINCIBLE":
            return self.cheats.invincible
        elif option == "FREEZE GHOSTS":
            return self.cheats.freeze_ghosts
        elif option == "SPEED":
            return self.cheats.speed
        elif option == "INFINITE TIME":
            return self.cheats.infinite_time
        elif option == "SKIP LEVEL":
            return self.cheats.skip_level
        return None

    def _activate(self, option: str) -> None:
        """Applies pressing Enter to an option.

        Flips a toggle or SKIP LEVEL (pressing again cancels the
        request); +1 LIFE adds one more life to the request.

        Args:
            option: name of the confirmed option, taken from OPTIONS.
        """
        if option == "INVINCIBLE":
            self.cheats.invincible = not self.cheats.invincible
        elif option == "FREEZE GHOSTS":
            self.cheats.freeze_ghosts = not self.cheats.freeze_ghosts
        elif option == "SPEED":
            self.cheats.speed = not self.cheats.speed
        elif option == "INFINITE TIME":
            self.cheats.infinite_time = not self.cheats.infinite_time
        elif option == "+1 LIFE":
            self.cheats.extra_lives += 1
        elif option == "SKIP LEVEL":
            self.cheats.skip_level = not self.cheats.skip_level

    def on_enter(self) -> None:
        """Puts the cursor back on the first row each time it opens."""
        self.select = 0

    def handle_event(self, event: pygame.event.Event) -> None:
        """Moves the selection, activates the option or goes back to the
        pause.

        Up/down (or W/S, Z) wrap around from one end to the other, Enter
        or Space activate the selected row, Esc goes back to the pause
        menu.

        Args:
            event: event received by the main loop.
        """
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_DOWN or event.key == pygame.K_s:
                self.select = (self.select + 1) % len(self.OPTIONS)
            elif (event.key == pygame.K_UP or event.key == pygame.K_w
                    or event.key == pygame.K_z):
                self.select = (self.select - 1) % len(self.OPTIONS)
            elif event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                self._activate(self.OPTIONS[self.select])
            elif event.key == pygame.K_ESCAPE:
                self.state_machine.change("pause_menu")

    def draw(self, screen: Screen) -> None:
        """Draws the background, then one row per option in the frame.

        The rows share the height of the frame; the name is on the left,
        the checkbox (or the number of lives requested) on the right,
        on the same y.

        Args:
            screen: screen (pixel buffer) to draw on.
        """
        screen.draw_image(self.background, 0, 0)
        row_height = SCORES_AREA_HEIGHT // len(self.OPTIONS)
        for i, option in enumerate(self.OPTIONS):
            y = (SCORES_AREA_Y + i * row_height +
                 (row_height - CHECKBOX_SIZE) // 2)
            font = (self.fonts.highlight
                    if i == self.select else self.fonts.text)
            font.draw_text(screen, option, SCORES_AREA_X + CHEAT_MARGIN_X, y)
            active = self._is_active(option)
            right_x = (SCORES_AREA_X + SCORES_AREA_WIDTH -
                       CHEAT_MARGIN_X - CHECKBOX_SIZE)
            if active is not None:
                if active:
                    screen.draw_image(self.checkbox_on, right_x, y)
                else:
                    screen.draw_image(self.checkbox_off, right_x, y)
            else:
                pending = ""
                if option == "+1 LIFE" and self.cheats.extra_lives > 0:
                    pending = f"+{self.cheats.extra_lives}"
                if pending:
                    width = self.fonts.highlight.text_width(pending)
                    x = (SCORES_AREA_X + SCORES_AREA_WIDTH -
                         CHEAT_MARGIN_X - width)
                    self.fonts.highlight.draw_text(screen, pending, x, y)
