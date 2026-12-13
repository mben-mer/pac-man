"""Ghosts of the game: each one chooses its target in its own way."""
from .entities import Ghost, PacMan
from .render import Image


class Chaser(Ghost):
    """Chaser: follows Pac-Man directly from behind."""
    def __init__(self, pos: tuple[int, int],
                 image: Image, dim_image: Image,
                 pacman: PacMan, blue_image: Image, white_image: Image):
        """Places the chaser, not moving, on a cell.

        Args:
            pos: starting cell (x, y) in the grid.
            image: sprite of the ghost, already scaled to the maze.
            dim_image: dimmed sprite, shown in turn with the normal one
                while the ghost waits in its corner.
            pacman: Pac-Man, whose position the ghost reads.
            blue_image: sprite of the ghost while it is edible.
            white_image: white sprite, shown in turn with the blue one
                when the edible mode is ending.
        """
        super().__init__(pos, image, dim_image, pacman,
                         blue_image, white_image)
        self.timer = 200

    def choose_target(self) -> tuple[int, int]:
        """Targets Pac-Man's cell.

        Returns:
            Coordinates (x, y) of Pac-Man.
        """
        return (self.pacman.x, self.pacman.y)


class Ambusher(Ghost):
    """Ambusher: targets ahead of Pac-Man to cut him off."""

    AHEAD = 4   # number of cells targeted ahead of Pac-Man

    def __init__(self, pos: tuple[int, int],
                 image: Image, dim_image: Image,
                 pacman: PacMan, blue_image: Image, white_image: Image):
        """Places the ambusher, not moving, on a cell.

        Args:
            pos: starting cell (x, y) in the grid.
            image: sprite of the ghost, already scaled to the maze.
            dim_image: dimmed sprite, shown in turn with the normal one
                while the ghost waits in its corner.
            pacman: Pac-Man, whose position the ghost reads.
            blue_image: sprite of the ghost while it is edible.
            white_image: white sprite, shown in turn with the blue one
                when the edible mode is ending.
        """
        super().__init__(pos, image, dim_image, pacman,
                         blue_image, white_image)
        self.timer = 150

    def choose_target(self) -> tuple[int, int]:
        """Targets AHEAD cells ahead of Pac-Man, in his direction.

        If Pac-Man has not moved yet, his direction is (0, 0) and the
        target is his own cell.

        Returns:
            Coordinates (x, y) of the target cell, possibly outside
            the grid: remind_target corrects it afterwards.
        """
        dx, dy = self.pacman.direction
        return (self.pacman.x + dx * self.AHEAD,
                self.pacman.y + dy * self.AHEAD)


class Pincer(Ghost):
    """Pincer: targets the side of Pac-Man opposite to the chaser.

    Together with the chaser, it traps Pac-Man: one comes from behind,
    the other from the opposite side.
    """

    def __init__(self, pos: tuple[int, int],
                 image: Image, dim_image: Image,
                 pacman: PacMan, chaser: Chaser,
                 blue_image: Image, white_image: Image) -> None:
        """Places the ghost, not moving, on a cell and keeps the chaser.

        Args:
            pos: starting cell (x, y) in the grid.
            image: sprite of the ghost, already scaled to the maze.
            dim_image: dimmed sprite, shown in turn with the normal one
                while the ghost waits in its corner.
            pacman: Pac-Man, whose position the ghost reads.
            chaser: the chaser, whose position is used for the target.
            blue_image: sprite of the ghost while it is edible.
            white_image: white sprite, shown in turn with the blue one
                when the edible mode is ending.
        """
        super().__init__(pos, image, dim_image, pacman,
                         blue_image, white_image)
        self.chaser = chaser
        self.timer = 100

    def choose_target(self) -> tuple[int, int]:
        """Targets the point symmetric to the chaser around Pac-Man.

        The move from the chaser to Pac-Man is applied a second time,
        starting from Pac-Man.

        Returns:
            Coordinates (x, y) of the target cell, possibly outside
            the grid: remind_target corrects it afterwards.
        """
        pos_x = (self.pacman.x - self.chaser.x) + self.pacman.x
        pos_y = (self.pacman.y - self.chaser.y) + self.pacman.y
        return (pos_x, pos_y)


class Patroller(Ghost):
    """Patroller: goes around the corners, chases Pac-Man when close.

    Two thresholds avoid going back and forth: it starts chasing under
    CHASE_DISTANCE, and only goes back to its patrol beyond
    PATROL_DISTANCE. In between, it keeps its previous decision.
    """

    CHASE_DISTANCE = 5     # closer than that: chases Pac-Man
    PATROL_DISTANCE = 9    # further than that: back to the patrol

    def __init__(self, pos: tuple[int, int],
                 image: Image, dim_image: Image,
                 pacman: PacMan, blue_image: Image, white_image: Image,
                 route: list[tuple[int, int]]) -> None:
        """Places the ghost, not moving, on a cell, in patrol mode.

        Args:
            pos: starting cell (x, y) in the grid.
            image: sprite of the ghost, already scaled to the maze.
            dim_image: dimmed sprite, shown in turn with the normal one
                while the ghost waits in its corner.
            pacman: Pac-Man, whose position the ghost reads.
            blue_image: sprite of the ghost while it is edible.
            white_image: white sprite, shown in turn with the blue one
                when the edible mode is ending.
            route: the corners to visit, in the order of the patrol.
        """
        super().__init__(pos, image, dim_image, pacman,
                         blue_image, white_image)
        self.route = route
        self.route_index = self.first_corner()
        self.chasing = False

    def first_corner(self) -> int:
        """Returns the index of the corner after its start cell.

        Returns:
            The index of the first corner to visit (0 if the start cell
            is not a corner of the patrol).
        """
        if self.spawn_pos in self.route:
            return (self.route.index(self.spawn_pos) + 1) % len(self.route)
        return 0

    def respawn(self) -> None:
        """Puts the ghost back in its corner, in patrol mode, at the start."""
        super().respawn()
        self.route_index = self.first_corner()
        self.chasing = False

    def choose_target(self) -> tuple[int, int]:
        """Targets Pac-Man if he is close, otherwise the next corner.

        When the ghost reaches the targeted corner, it moves on to the
        next one. The distance is the Manhattan distance, ignoring walls.

        Returns:
            Coordinates (x, y) of Pac-Man when chasing, or of the corner.
        """
        distance = (abs(self.pacman.x - self.x)
                    + abs(self.pacman.y - self.y))
        if distance < self.CHASE_DISTANCE:
            self.chasing = True
        elif distance > self.PATROL_DISTANCE:
            self.chasing = False
        if self.chasing:
            return (self.pacman.x, self.pacman.y)
        if (self.x, self.y) == self.route[self.route_index]:
            self.route_index = (self.route_index + 1) % len(self.route)
        return self.route[self.route_index]
