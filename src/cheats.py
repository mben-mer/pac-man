"""State of the cheat mode, shared by the cheat menu, the HUD and the game."""


class Cheats:
    """Keeps the state of the cheat mode, without drawing or applying it.

    Created once (in App) and shared: the cheat menu changes it, the HUD
    and the game (Game, Level) read it.

    Two kinds of cheats:
    - toggles (invincible, freeze_ghosts, speed, infinite_time) stay
      on until they are turned off;
    - requests (extra_lives, skip_level) are one-shot: the game applies
      them, then resets them.
    """

    def __init__(self) -> None:
        """Starts with every cheat turned off and no request."""
        self.invincible: bool = False
        self.freeze_ghosts: bool = False
        self.speed: bool = False
        self.infinite_time: bool = False
        self.skip_level: bool = False
        self.extra_lives: int = 0

    def any_active(self) -> bool:
        """Tells whether at least one toggle is on.

        Requests do not count: they are reset as soon as they are
        applied, so they would only be visible for one frame.

        Returns:
            True if at least one toggle is on, False otherwise.
        """
        return any([self.invincible,
                    self.freeze_ghosts,
                    self.speed,
                    self.infinite_time])
