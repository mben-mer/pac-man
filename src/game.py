"""Current game: sequence of levels, lives and controls."""
import sys
from typing import Any, TYPE_CHECKING

import pygame
from mazegenerator import MazeGenerator

from .level import Level
from .render import Screen
from .hud import Hud
from .cheats import Cheats
from .state_machine import State, StateMachine
if TYPE_CHECKING:
    from .menus import EndScreen


class Game(State):
    """Current game: keeps what lasts for the whole game.

    Lives and the level index stay here from one level to the next; the
    maze, Pac-Man and the ghosts belong to the current level
    (self.level), created again for each new level.
    """

    def __init__(self, state_machine: StateMachine, end_screen: "EndScreen",
                 hud: Hud, cheats: Cheats, param_game: dict[str, Any]) -> None:
        """Prepares the game from the validated configuration.

        No level is created yet: new_game() does it when the player
        starts a game.

        Args:
            state_machine: state machine that owns this game.
            end_screen: end screen, which receives the result of the game.
            hud: HUD drawn on the sides during the game.
            cheats: state of the cheat mode, shared with the cheat menu.
            param_game: validated configuration (dico_game from the
                parser).
        """
        super().__init__(state_machine)
        self.end_screen = end_screen
        self.hud = hud
        self.cheats = cheats
        self.param_game = param_game
        self.index = 0
        self.levels: list[tuple[int, int]] = []
        self.level: Level | None = None
        self.lives: int = self.param_game["lives"]
        self.score: int = 0
        self.create_levels()

    def create_levels(self) -> None:
        """Fills self.levels with the size (width, height) of the levels.

        Call it only once: each call adds all the levels.
        """
        for level in self.param_game['levels']:
            self.levels.append((level['width'], level['height']))

    def load_level(self) -> bool:
        """Generates the maze of level self.index and creates that level.

        The first level uses the seed of the config, the next ones a
        random maze (seed=0). If generating or creating the level fails,
        a message is printed and the game goes back to the main menu,
        without a traceback.

        The caller must check first that self.index is an existing level
        (otherwise, the game is won).

        Returns:
            True if the level is ready, False if it could not be created.
        """
        seed = self.param_game["seed"] if self.index == 0 else 0
        try:
            maze = MazeGenerator(self.levels[self.index],
                                 seed=seed, perfect=False)
            self.level = Level(self.state_machine,
                               self.param_game["pacgum"],
                               self.param_game["points_per_pacgum"],
                               self.param_game["points_per_super_pacgum"],
                               self.param_game["points_per_ghost"],
                               self.param_game["level_max_time"],
                               self.lives,
                               self.score,
                               self.cheats,
                               maze, self.index)
        except Exception as e:
            print(f"Error: level {self.index + 1} could not be generated "
                  f"({type(e).__name__}: {e}), back to main menu",
                  file=sys.stderr)
            self.state_machine.change("main_menu")
            return False
        return True

    def new_game(self) -> bool:
        """Resets the game and loads the first level.

        Pending cheat requests (lives, level skip) are cancelled; the
        toggles stay as they are.

        Returns:
            True if the first level is ready, False otherwise: the game
            must not start then.
        """
        self.index = 0
        self.lives = self.param_game["lives"]
        self.score = 0
        self.cheats.extra_lives = 0
        self.cheats.skip_level = False
        return self.load_level()

    def on_exit(self) -> None:
        """Forwards leaving the state to the current level (pause, menu)."""
        assert self.level is not None
        self.level.on_exit()

    def update(self) -> None:
        """Advances the current level and handles the end of the game.

        Lives requested by the cheat are first added to the level. Score
        and lives are copied from the level right after its update,
        before anything else, so that no point is lost. A level skip
        requested by the cheat ends the level. Level finished: go to the
        next one or, after the last one, the game is won. Lives at 0:
        the game is lost. In both cases, the result (with the score) is
        given to the end screen, then the game switches to it. If the
        next level cannot be created, the game stops and goes back to
        the main menu.
        """
        assert self.level is not None

        if self.cheats.extra_lives > 0:
            self.level.lives += self.cheats.extra_lives
            self.cheats.extra_lives = 0

        self.level.update()

        self.score = self.level.score
        self.lives = self.level.lives

        if self.cheats.skip_level:
            self.level.end = True
            self.cheats.skip_level = False

        if self.level.end:
            self.index += 1
            if self.index >= len(self.levels):
                self.end_screen.set_result(True, self.score)
                self.state_machine.change("end_screen")
                return
            if not self.load_level():
                return

        if self.lives <= 0:
            self.end_screen.set_result(False, self.score)
            self.state_machine.change("end_screen")

    def draw(self, screen: Screen) -> None:
        """Draws the current level, then the HUD on top of it.

        Args:
            screen: screen (pixel buffer) to draw on.
        """
        assert self.level is not None
        self.level.draw(screen)
        self.hud.draw(screen, self)

    def handle_event(self, event: pygame.event.Event) -> None:
        """Forwards a keyboard event to the current level.

        Args:
            event: event received by the main loop.
        """
        assert self.level is not None
        self.level.handle_event(event)
