"""State machine: switches from one screen of the game to another."""
from abc import ABC, abstractmethod
import pygame

from .render import Screen


class State(ABC):
    """Screen of the game (menu, game...) managed by a StateMachine.

    Each state receives the events, updates and draws itself only while
    it is the current state of the machine.
    """

    def __init__(self, state_machine: "StateMachine") -> None:
        """Initialises the state.

        Args:
            state_machine: state machine that owns this state, used to
                change state or quit the program.
        """
        self.state_machine = state_machine

    @abstractmethod
    def handle_event(self, event: pygame.event.Event) -> None:
        """Handles a pygame event (key pressed, released...).

        Args:
            event: event received by the main loop.
        """
        pass

    def on_enter(self) -> None:
        """Called when the machine switches to this state."""
        pass

    def on_exit(self) -> None:
        """Called when the machine leaves this state."""
        pass

    def update(self) -> None:
        """Updates the logic of the state, once per frame."""
        pass

    @abstractmethod
    def draw(self, screen: Screen) -> None:
        """Draws the state on the screen, once per frame.

        Args:
            screen: screen (pixel buffer) to draw on.
        """
        pass


class StateMachine:
    """Manages the states of the game and forwards everything to the
    current state.
    """

    def __init__(self) -> None:
        """Creates an empty running machine, with no current state."""
        self.states: dict[str, State] = {}
        self.current_state: State | None = None
        self.running: bool = True

    def add(self, state_name: str, state: State) -> None:
        """Registers a state under a name.

        Args:
            state_name: name used later with change().
            state: state to register.
        """
        self.states[state_name] = state

    def change(self, state_name: str) -> None:
        """Switches to another state.

        Calls on_exit() of the current state, then on_enter() of the new
        one.

        Args:
            state_name: name of the state, as given to add().
        """
        if self.current_state is not None:
            self.current_state.on_exit()
        self.current_state = self.states[state_name]
        self.current_state.on_enter()

    def handle_event(self, event: pygame.event.Event) -> None:
        """Forwards an event to the current state.

        Args:
            event: event received by the main loop.
        """
        if self.current_state is not None:
            self.current_state.handle_event(event)

    def update(self) -> None:
        """Updates the current state."""
        if self.current_state is not None:
            self.current_state.update()

    def draw(self, screen: Screen) -> None:
        """Draws the current state.

        Args:
            screen: screen (pixel buffer) to draw on.
        """
        if self.current_state is not None:
            self.current_state.draw(screen)
