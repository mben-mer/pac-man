"""Application: window, state machine and main loop.

Started by pac-man.py, which passes it the validated configuration.
"""
import pygame
from typing import Any
from .render import Screen
from .colors import BLACK
from .constants import SCREEN_WIDTH, SCREEN_HEIGHT, FPS, HIGHSCORE_FILE
from .state_machine import StateMachine
from .menus import (MainMenu, PauseMenu,
                    InstructionsScreen, HighscoresScreen,
                    EndScreen, CheatMenu)
from .game import Game
from .highscores import Highscores
from .fonts import Fonts
from .hud import Hud
from .cheats import Cheats


class App:
    """Main program: creates the window and the states, and runs the
    loop.
    """

    def __init__(self, config_value: dict[str, Any]) -> None:
        """Prepares the application, without opening the window yet.

        Args:
            config_value: validated configuration (dico_game from the
                parser), passed on to the game.
        """
        self.param_game = config_value

    def run(self) -> None:
        """Opens the window and runs the main loop at FPS frames per
        second.

        Returns when the state machine stops or the window is closed.
        """
        pygame.init()
        window = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        screen = Screen(SCREEN_WIDTH, SCREEN_HEIGHT)
        pygame.display.set_caption("PacMan 42")
        clock = pygame.time.Clock()

        fonts = Fonts()
        cheats = Cheats()
        highscores = Highscores(HIGHSCORE_FILE)
        machine = StateMachine()
        end_screen = EndScreen(machine, fonts, highscores)
        hud = Hud(fonts, highscores, cheats)
        game = Game(machine, end_screen, hud, cheats, self.param_game)
        machine.add("game", game)
        machine.add("main_menu", MainMenu(machine, game))
        machine.add("pause_menu", PauseMenu(machine))
        machine.add("instructions", InstructionsScreen(machine))
        machine.add("highscores", HighscoresScreen(machine, fonts, highscores))
        machine.add("end_screen", end_screen)
        machine.add("cheat_menu", CheatMenu(machine, fonts, cheats))
        machine.change("main_menu")

        while machine.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    machine.running = False
                else:
                    machine.handle_event(event)

            machine.update()

            screen.fill(BLACK)

            machine.draw(screen)

            screen.put_to_window(window)
            clock.tick(FPS)

        pygame.quit()
