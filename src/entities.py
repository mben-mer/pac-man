"""Entities that move in the maze: Pac-Man and the ghosts."""
import random
from abc import ABC, abstractmethod
from collections import deque
from .render import Screen, Image


class Entity(ABC):
    """Entity of the maze: moves from cell to cell and slides between
    two cells.

    Its logical position (x, y) is always a whole cell of the grid; only
    the display places it between two cells during a step.
    """
    TOUCH_DISTANCE = 0.5
    MOVE_DELAY = 14
    WALLS = {(0, -1): 1,    # north
             (1, 0): 2,     # east
             (0, 1): 4,     # south
             (-1, 0): 8}    # west

    def __init__(self, pos: tuple[int, int], image: Image) -> None:
        """Places the entity, not moving, on a cell.

        Args:
            pos: starting cell (x, y) in the grid.
            image: sprite of the entity, already scaled to the maze.
        """
        self.x = pos[0]
        self.y = pos[1]
        self.spawn_pos: tuple[int, int] = pos
        self.image = image
        self.moving = (0, 0)
        self.move_timer = 0

    def respawn(self) -> None:
        """Puts the entity back, not moving, on its start cell."""
        self.x = self.spawn_pos[0]
        self.y = self.spawn_pos[1]
        self.moving = (0, 0)
        self.move_timer = 0

    def can_move(self, dx: int, dy: int, grid: list[list[int]]) -> bool:
        """Tells whether no wall blocks the direction from the current cell.

        Args:
            dx: horizontal direction (-1, 0 or 1).
            dy: vertical direction (-1, 0 or 1).
            grid: grid of the maze, one wall integer per cell.

        Returns:
            True if the way is free, False if there is a wall.
        """
        wall = self.WALLS[(dx, dy)]
        if (grid[self.y][self.x] & wall) == 0:
            return True
        return False

    @abstractmethod
    def choose_step(self, grid: list[list[int]]) -> None:
        """Decides the direction of the next step (self.moving), to
        override.

        Called when the entity is not moving or reaches a cell. Must put
        (0, 0) in self.moving if the entity does not move.

        Args:
            grid: grid of the maze.
        """
        pass

    def update(self, grid: list[list[int]]) -> None:
        """Advances the current step, once per frame.

        A step lasts MOVE_DELAY frames; at the end, the entity reaches
        the next cell and decides the next step right away.

        Args:
            grid: grid of the maze.
        """
        if self.moving == (0, 0):
            self.choose_step(grid)
            return
        self.move_timer += 1
        if self.move_timer == self.MOVE_DELAY:
            self.move_timer = 0
            self.x += self.moving[0]
            self.y += self.moving[1]
            self.choose_step(grid)

    def screen_pos(self) -> tuple[float, float]:
        """Returns the real position of the entity, between two cells if
        needed.

        It is the position drawn on the screen: the logical cell, shifted
        in the direction of the step according to its progress
        (move_timer).

        Returns:
            Coordinates (x, y) in cells, possibly not whole numbers.
        """
        progress = self.move_timer / self.MOVE_DELAY
        return (self.x + self.moving[0] * progress,
                self.y + self.moving[1] * progress)

    def touches(self, other: "Entity") -> bool:
        """Tells whether this entity touches another one on the screen.

        Compares the real positions (not the logical cells): two entities
        that cross or follow each other touch as soon as the gap between
        them goes under TOUCH_DISTANCE.

        Args:
            other: the other entity (for example a ghost).

        Returns:
            True if the two entities touch, False otherwise.
        """
        x1, y1 = self.screen_pos()
        x2, y2 = other.screen_pos()
        return abs(x1 - x2) + abs(y1 - y2) < self.TOUCH_DISTANCE

    def current_image(self) -> Image:
        """Returns the image to draw now, to override if it changes.

        Returns:
            The sprite of the entity.
        """
        return self.image

    def draw(self, screen: Screen, cell_size: int,
             x_offset: int, y_offset: int) -> None:
        """Draws the sprite of the entity, centred in its cell, between
        two cells according to the progress of the step.

        Args:
            screen: screen (pixel buffer) to draw on.
            cell_size: size of a cell in pixels.
            x_offset: horizontal position of the maze on the screen.
            y_offset: vertical position of the maze on the screen.
        """
        image = self.current_image()
        progress = self.move_timer / self.MOVE_DELAY
        draw_x = self.x + self.moving[0] * progress
        draw_y = self.y + self.moving[1] * progress
        x_start = round((draw_x * cell_size) + x_offset)
        y_start = round((draw_y * cell_size) + y_offset)
        # the cell is larger than the sprite:
        #                                   share the free space around it
        padding_x = (cell_size - image.width) // 2
        padding_y = (cell_size - image.height) // 2
        screen.draw_image(image, x_start + padding_x, y_start + padding_y)


class PacMan(Entity):
    """Pac-Man: entity controlled with the keyboard.

    He keeps going straight as long as no wall stops him, and takes the
    pending turn as soon as the way is free.
    """

    DEFAULT_DIRECTION = (1, 0)   # faces right until he has moved
    # order of the images during a step (indexes in the list): 1 → 2 → 3 → 2
    ANIMATION = (0, 1, 2, 1)

    def __init__(self, pos: tuple[int, int], images: dict[tuple[int, int],
                 list[Image]]) -> None:
        """Places Pac-Man, not moving, on a cell.

        Args:
            pos: starting cell (x, y) in the grid.
            images: for each direction (dx, dy), its animation images,
                already scaled to the maze.
        """
        super().__init__(pos, images[self.DEFAULT_DIRECTION][0])
        self.images = images
        self.direction = (0, 0)
        self.next_direction = (0, 0)

    def respawn(self) -> None:
        """Puts Pac-Man back on his start cell and forgets his directions."""
        super().respawn()
        self.direction = (0, 0)
        self.next_direction = (0, 0)

    def current_image(self) -> Image:
        """Returns the animation image facing Pac-Man's direction.

        The image follows the progress of the current step (move_timer):
        the mouth opens and closes once per cell. When stopped,
        move_timer is 0, so he keeps the first image. He also keeps his
        last direction against a wall, and faces right until he has ever
        moved.

        Returns:
            The image matching self.direction and the moment of the step.
        """
        if self.direction == (0, 0):
            return self.image
        step = self.move_timer * len(self.ANIMATION) // self.MOVE_DELAY
        return self.images[self.direction][self.ANIMATION[step]]

    def choose_step(self, grid: list[list[int]]) -> None:
        """Decides the direction of the next step (self.moving).

        Tries the pending turn first, otherwise keeps going straight,
        otherwise stops.

        Args:
            grid: grid of the maze.
        """
        if self.next_direction != (0, 0):
            if self.can_move(self.next_direction[0],
                             self.next_direction[1], grid):
                self.direction = self.next_direction
                self.moving = self.next_direction
                return
        if self.direction != (0, 0):
            if self.can_move(self.direction[0], self.direction[1], grid):
                self.moving = self.direction
                return
        self.moving = (0, 0)


class Ghost(Entity):
    """Ghost: goes from cell to cell towards the cell chosen by the AI.

    Abstract class: each subclass only defines its target
    (choose_target). The rest is shared by all the ghosts: shortest path
    to the target, edible mode (flee, blinking, automatic end) and
    waiting in its corner after a respawn, where it blinks and cannot
    touch Pac-Man. All the durations are in frames (60 per second).
    """

    RES_DELAY = 300            # wait in the corner after a respawn (5 s)
    MOVE_DELAY = 24
    CLOSED_CELL = 15
    EDIBLE_DURATION = 500      # total length of the edible mode
    BLINK_DURATION = 150       # last frames: the ghost blinks
    BLINK_PERIOD = 10          # frames between two image changes

    def __init__(self, pos: tuple[int, int],
                 image: Image, dim_image: Image, pacman: PacMan,
                 blue_image: Image, white_image: Image) -> None:
        """Places the ghost, not moving, on a cell.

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
        super().__init__(pos, image)
        self.pacman: PacMan = pacman
        self.blue_image = blue_image
        self.white_image = white_image
        self.copie_image = image
        self.dim_image = dim_image
        self.is_edible = False
        self.edible_timer = 0
        self.is_respawn = False
        self.timer = 0
        self.rng = random.Random()

    def increase_difficulty(self, index: int) -> None:
        """Speeds the ghost up according to the level, never under 16.

        Called once, when the ghost is created (Level.__init__): a step
        lasts MOVE_DELAY - index frames (24 at level 1, 23 at level 2...),
        never fewer than 16, to stay slower than Pac-Man (14). Starting
        again from Ghost.MOVE_DELAY, the class value, avoids adding up if
        it is called again.

        Args:
            index: index of the level (0 for the first one).
        """
        self.MOVE_DELAY = max(16, Ghost.MOVE_DELAY - index)

    def update(self, grid: list[list[int]]) -> None:
        """Advances the edible mode and the current step, by one frame.

        After a respawn, the ghost waits RES_DELAY frames in its corner
        before leaving again. A step lasts MOVE_DELAY frames; at the end,
        it reaches the next cell and decides the next step right away.

        Args:
            grid: grid of the maze.
        """
        self.update_edible()
        if self.is_respawn:
            self.timer += 1
            if self.timer >= self.RES_DELAY:
                self.timer = 0
                self.is_respawn = False
            return
        if self.moving == (0, 0):
            self.choose_step(grid)
            return
        self.move_timer += 1
        if self.move_timer == self.MOVE_DELAY:
            self.move_timer = 0
            self.x += self.moving[0]
            self.y += self.moving[1]
            self.choose_step(grid)

    def respawn(self) -> None:
        """Puts the ghost back in its corner to wait RES_DELAY frames."""
        super().respawn()
        self.is_respawn = True
        self.timer = 0

    def hold(self, frames: int) -> None:
        """Makes the ghost wait where it is for a number of frames.

        Uses the same wait as after a respawn: the counter starts so that
        it reaches RES_DELAY after `frames` frames.

        Args:
            frames: number of frames to wait (0: it leaves right away).
        """
        self.is_respawn = frames > 0
        self.timer = self.RES_DELAY - frames

    def edible(self) -> None:
        """Makes the ghost edible for EDIBLE_DURATION frames.

        Called for each super pac-gum: the mode starts again from the
        beginning, blinking included.
        """
        self.is_edible = True
        self.edible_timer = self.EDIBLE_DURATION
        self.image = self.blue_image

    def not_edible(self) -> None:
        """Gives the ghost back its normal state and image."""
        self.is_edible = False
        self.edible_timer = 0
        self.image = self.copie_image

    def update_edible(self) -> None:
        """Counts down the edible mode: blinking at the end, then stop."""
        if not self.is_edible:
            return
        self.edible_timer -= 1
        if self.edible_timer <= 0:
            self.not_edible()
        elif self.edible_timer <= self.BLINK_DURATION:
            blink_on = (self.edible_timer // self.BLINK_PERIOD) % 2 == 0
            self.image = self.white_image if blink_on else self.blue_image

    def is_active(self) -> bool:
        """Tells whether the ghost is in play (not waiting in its corner).

        A waiting ghost can neither touch Pac-Man nor be eaten.

        Returns:
            True if the ghost is in play, False if it is waiting.
        """
        return not self.is_respawn

    def current_image(self) -> Image:
        """Returns the image to draw now.

        While waiting in its corner, a non-edible ghost switches every
        BLINK_PERIOD frames between its sprite and its dimmed version:
        it stays visible (even when frozen by the cheat) while showing
        that it is inactive. An edible ghost keeps its blue or white
        image, so as not to mix the two signals.

        Returns:
            The dimmed version every other period while a non-edible
            ghost waits, otherwise the current image (normal, blue or
            white).
        """
        if (self.is_respawn and not self.is_edible
                and (self.timer // self.BLINK_PERIOD) % 2 == 1):
            return self.dim_image
        return self.image

    @abstractmethod
    def choose_target(self) -> tuple[int, int]:
        """Returns the cell targeted by the ghost, to override.

        The cell may be outside the grid or closed: remind_target
        corrects it afterwards.

        Returns:
            Coordinates (x, y) of the target cell.
        """

    def remind_target(self, target: tuple[int, int],
                      grid: list[list[int]]) -> tuple[int, int]:
        """Turns a raw target into a reachable cell of the maze.

        The target is first brought back into the grid. If it falls on a
        closed cell (the "42" pattern), the closest free cell is taken.

        Args:
            target: cell (x, y) chosen by choose_target, maybe invalid.
            grid: grid of the maze, one wall integer per cell.

        Returns:
            A cell (x, y) inside the grid and not closed.
        """
        height = len(grid)
        width = len(grid[0])
        x, y = target
        x = max(0, min(x, width - 1))
        y = max(0, min(y, height - 1))
        if grid[y][x] != self.CLOSED_CELL:
            return (x, y)
        for distance in range(1, max(width, height)):
            for dy in range(-distance, distance + 1):
                for dx in range(-distance, distance + 1):
                    nx = x + dx
                    ny = y + dy
                    if (0 <= nx < width and 0 <= ny < height
                            and grid[ny][nx] != self.CLOSED_CELL):
                        return (nx, ny)
        return (self.pacman.x, self.pacman.y)

    @staticmethod
    def is_valid_cell(x: int, y: int, width: int, height: int) -> bool:
        """Tells whether a cell is inside the grid.

        Args:
            x: column of the cell.
            y: row of the cell.
            width: width of the grid (number of columns).
            height: height of the grid (number of rows).

        Returns:
            True if the cell exists in the grid, False otherwise.
        """
        return (0 <= x < width) and (0 <= y < height)

    def is_open(self, x: int, y: int,
                grid: list[list[int]]) -> list[tuple[int, int]]:
        """Lists the neighbouring cells reachable from a cell.

        A neighbour is reachable if it is inside the grid and no wall
        separates the two cells.

        Args:
            x: column of the start cell.
            y: row of the start cell.
            grid: grid of the maze.

        Returns:
            The neighbouring cells (x, y) reachable in one step.
        """
        result: list[tuple[int, int]] = []
        w = len(grid[0])
        h = len(grid)
        for k, v in self.WALLS.items():
            dx, dy = k
            if (self.is_valid_cell(x + dx, y + dy, w, h)
                    and not grid[y][x] & v):
                result.append((x + dx, y + dy))
        return result

    def path_target(self, grid: list[list[int]],
                    target: tuple[int, int]) -> list[tuple[int, int]]:
        """Looks for the shortest path from the ghost to the target (BFS).

        Args:
            grid: grid of the maze.
            target: cell (x, y) to reach.

        Returns:
            The cells of the path, from the ghost's cell to the target,
            both included; an empty list if the target is unreachable.
        """
        start = (self.x, self.y)
        queue: deque[tuple[int, int]] = deque([start])
        previous: dict[tuple[int, int], tuple[int, int] | None] = {
            start: None}
        while queue:
            current = queue.popleft()
            if current == target:
                break
            x, y = current
            for cell in self.is_open(x, y, grid):
                if cell not in previous:
                    previous[cell] = current
                    queue.append(cell)
        if target not in previous:
            return []
        res: list[tuple[int, int]] = []
        end = target
        parent = previous[end]
        while parent is not None:
            res.append(end)
            end = parent
            parent = previous[end]
        res.append(end)
        return res[::-1]

    def free_directions(self,
                        grid: list[list[int]]) -> list[tuple[int, int]]:
        """Lists the directions without a wall from the current cell.

        Args:
            grid: grid of the maze.

        Returns:
            The possible directions (dx, dy).
        """
        return [direction for direction in self.WALLS
                if self.can_move(direction[0], direction[1], grid)]

    def flee_step(self, grid: list[list[int]]) -> tuple[int, int]:
        """Chooses the direction that takes the ghost furthest from Pac-Man.

        Turning back is only taken when there is no other choice, to
        avoid going back and forth on the spot. In case of a tie, the
        choice is random.

        Args:
            grid: grid of the maze.

        Returns:
            The direction (dx, dy) of the next step, (0, 0) if blocked.
        """
        directions = self.free_directions(grid)
        back = (-self.moving[0], -self.moving[1])
        if len(directions) > 1 and back in directions:
            directions.remove(back)
        if not directions:
            return (0, 0)

        def distance(direction: tuple[int, int]) -> int:
            """Manhattan distance between Pac-Man and the neighbouring cell.

            Args:
                direction: direction (dx, dy) tried from the current cell.

            Returns:
                Number of cells (in straight lines, ignoring walls)
                between the neighbouring cell in this direction and
                Pac-Man.
            """
            nx = self.x + direction[0]
            ny = self.y + direction[1]
            return abs(nx - self.pacman.x) + abs(ny - self.pacman.y)

        best = max(distance(direction) for direction in directions)
        return self.rng.choice([direction for direction in directions
                                if distance(direction) == best])

    def choose_step(self, grid: list[list[int]]) -> None:
        """Decides the direction of the next step (self.moving).

        When edible, the ghost flees from Pac-Man. Otherwise, it follows
        the first step of the shortest path to its target; with no path,
        it takes a random free direction; already on its target, it does
        not move.

        Args:
            grid: grid of the maze.
        """
        if self.is_edible:
            self.moving = self.flee_step(grid)
            return
        target = self.remind_target(self.choose_target(), grid)
        path = self.path_target(grid, target)
        if not path:
            directions = self.free_directions(grid)
            self.moving = (self.rng.choice(directions) if directions
                           else (0, 0))
        elif len(path) == 1:
            self.moving = (0, 0)
        else:
            self.moving = (path[1][0] - self.x, path[1][1] - self.y)
