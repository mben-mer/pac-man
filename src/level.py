"""Current level: maze, Pac-Man, ghosts and contacts."""
import pygame
import sys
from mazegenerator import MazeGenerator
import random
from .colors import DARK_BLUE
from .constants import (GHOSTS_DIR, MAZE_AREA_HEIGHT, MAZE_AREA_WIDTH,
                        MIN_CELL_SIZE, PACMAN_DIR, SCREEN_HEIGHT,
                        SCREEN_WIDTH, SPRITE_CELL_RATIO,
                        PACGUM_DIR, SPACGUM_DIR, FPS, BLUE_GHOST, WHITE_GHOST)
from .entities import Ghost, PacMan
from .ghosts import Ambusher, Chaser, Pincer, Patroller
from .render import Image, Screen
from .state_machine import State, StateMachine
from .cheats import Cheats


class Level(State):
    """A level: its maze, Pac-Man and the four ghosts.

    Created again by the game (Game) for each new level. It moves the
    entities, handles the contacts and counts the lives left, which the
    game reads again at each frame.
    """
    RELEASE_DELAYS = [60, 120, 240, 300]
    CLOSED_CELL = 15
    KEY_DIRECTIONS = {
        pygame.K_UP: (0, -1),
        pygame.K_w: (0, -1),
        pygame.K_z: (0, -1),
        pygame.K_DOWN: (0, 1),
        pygame.K_s: (0, 1),
        pygame.K_LEFT: (-1, 0),
        pygame.K_a: (-1, 0),
        pygame.K_q: (-1, 0),
        pygame.K_RIGHT: (1, 0),
        pygame.K_d: (1, 0)}
    GHOST_SPRITES = ["pinky", "inky", "blinky", "clyde"]
    PACMAN_SPRITES = {(1, 0): "right",
                      (-1, 0): "left",
                      (0, -1): "up",
                      (0, 1): "down"}
    SPEED_MULTIPLIER = 2

    def __init__(self, state_machine: StateMachine, nb_pacgum: int,
                 points_per_pacgum: int, points_per_super_pacgum: int,
                 points_per_ghost: int, level_max_time: int, lives: int,
                 score: int, cheats: Cheats, maze: MazeGenerator,
                 index: int) -> None:
        """Prepares the level and places the entities on free cells.

        Pac-Man starts near the centre, each ghost near a corner. The
        ghosts are sped up according to the level when they are created.

        Args:
            state_machine: state machine of the game (for the pause).
            nb_pacgum: number of pac-gums in the level (None or too
                large: every free cell gets one).
            points_per_pacgum: points earned per pac-gum.
            points_per_super_pacgum: points earned per super pac-gum.
            points_per_ghost: points earned per eaten ghost.
            level_max_time: time limit of the level, in seconds.
            lives: Pac-Man's lives left at the start of the level.
            score: score of the game at the start of the level.
            cheats: state of the cheat mode, read at each update.
            maze: maze generated for this level.
            index: index of the level (0 for the first one): the ghosts
                go a little faster at each level.

        Raises:
            ValueError: if the maze is too large for the screen, or if
                no cell is free to place an entity.
        """
        super().__init__(state_machine)
        self.nb_pacgum = nb_pacgum
        self.points_per_pacgum = points_per_pacgum
        self.points_per_super_pacgum = points_per_super_pacgum
        self.points_per_ghost = points_per_ghost
        self.level_max_time = level_max_time
        self.frame_left: int = 0
        self.reset_timer()
        self.maze = maze
        self.maze_grid = maze.maze
        self.maze_height = len(self.maze_grid)
        self.maze_width = len(self.maze_grid[0])
        self.lives = lives
        self.score: int = score
        self.end = False
        self.cheats = cheats
        self.index = index

        cell_size = min((MAZE_AREA_WIDTH - 1) // self.maze_width,
                        (MAZE_AREA_HEIGHT - 1) // self.maze_height)
        if cell_size < MIN_CELL_SIZE:
            raise ValueError(f"maze {self.maze_width}x"
                             f"{self.maze_height} too large for the screen")
        self.cell_size: int = cell_size

        self.sprite_size: int = int(cell_size * SPRITE_CELL_RATIO)
        self.x_offset: int = (
            SCREEN_WIDTH - self.cell_size * self.maze_width) // 2
        self.y_offset: int = (
            SCREEN_HEIGHT - self.cell_size * self.maze_height) // 2

        self.corners: list[tuple[int, int]] = [
            (0, 0),
            (0, self.maze_height - 1),
            (self.maze_width - 1, 0),
            (self.maze_width - 1, self.maze_height - 1)]

        pacman_spawn = self.find_spawn((self.maze_width // 2,
                                        self.maze_height // 2))

        ghosts_spawn = [self.find_spawn(pos) for pos in self.corners]

        sprite_size = (self.sprite_size, self.sprite_size)
        pacman_images = {
            direction: [Image(f"{PACMAN_DIR}-{name}/{frame}.png",
                              sprite_size)
                        for frame in (1, 2, 3)]
            for direction, name in self.PACMAN_SPRITES.items()}

        ghost_images = [Image(f"{GHOSTS_DIR}/{name}.png", sprite_size)
                        for name in self.GHOST_SPRITES]
        ghost_dim_images = [Image(f"{GHOSTS_DIR}/{name}_dim.png", sprite_size)
                            for name in self.GHOST_SPRITES]
        blue_ghost = Image(BLUE_GHOST, sprite_size)
        white_ghost = Image(WHITE_GHOST, sprite_size)

        self.pacman = PacMan(pacman_spawn, pacman_images)
        chaser = Chaser(ghosts_spawn[0], ghost_images[0], ghost_dim_images[0],
                        self.pacman, blue_ghost, white_ghost)
        ambusher = Ambusher(ghosts_spawn[1], ghost_images[1],
                            ghost_dim_images[1], self.pacman,
                            blue_ghost, white_ghost)
        pincer = Pincer(ghosts_spawn[2], ghost_images[2], ghost_dim_images[2],
                        self.pacman, chaser, blue_ghost, white_ghost)
        # patrol of the patroller: the four corners, clockwise
        route = [(0, 0),
                 (self.maze_width - 1, 0),
                 (self.maze_width - 1, self.maze_height - 1),
                 (0, self.maze_height - 1)]
        patroller = Patroller(ghosts_spawn[3], ghost_images[3],
                              ghost_dim_images[3], self.pacman,
                              blue_ghost, white_ghost, route)
        self.ghosts: list[Ghost] = [chaser, ambusher, pincer, patroller]
        for ghost in self.ghosts:
            ghost.increase_difficulty(self.index)
        self.release_ghosts()

        self.gum_image = Image(PACGUM_DIR)
        self.super_image = Image(SPACGUM_DIR)
        self.rand = random.Random()
        self.super_gum: set[tuple[int, int]] = set()
        self.gum: set[tuple[int, int]] = set()
        self.construct_gum()

    def on_exit(self) -> None:
        """Cancels the pending turn when leaving the game (pause, menu)."""
        self.pacman.next_direction = (0, 0)

    def handle_event(self, event: pygame.event.Event) -> None:
        """Handles the pause (Esc) and Pac-Man's turns.

        A turn stays pending as long as its key is held down.

        Args:
            event: event received by the main loop.
        """
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                self.state_machine.change("pause_menu")
            elif event.key in self.KEY_DIRECTIONS:
                self.pacman.next_direction = self.KEY_DIRECTIONS[event.key]
        elif event.type == pygame.KEYUP:
            if event.key in self.KEY_DIRECTIONS:
                direction = self.KEY_DIRECTIONS[event.key]
                if direction == self.pacman.next_direction:
                    self.pacman.next_direction = (0, 0)

    def construct_supergum(self) -> None:
        """Places a super pac-gum in each of the four corners."""
        self.super_gum = set(self.corners)

    def cell_for_gum(self) -> list[tuple[int, int]]:
        """Lists the cells where a pac-gum can be placed.

        Excluded: closed cells (the "42"), the super pac-gum corners and
        Pac-Man's start cell.

        Returns:
            The available cells (x, y).
        """
        pacman = (self.pacman.x, self.pacman.y)
        cells: list[tuple[int, int]] = []
        for y in range(self.maze_height):
            for x in range(self.maze_width):
                if self.maze_grid[y][x] == self.CLOSED_CELL:
                    continue
                if (x, y) in self.super_gum or (x, y) == pacman:
                    continue
                cells.append((x, y))
        return cells

    def construct_gum(self) -> None:
        """Places the super pac-gums, then nb_pacgum random pac-gums.

        If the level does not have enough free cells, every available
        cell gets a pac-gum and a message says so.
        """
        self.construct_supergum()
        cells = self.cell_for_gum()
        count = self.nb_pacgum
        if count is None:
            print(f"Warning: no pacgum count given, "
                  f"{len(cells)} pacgums placed (all free cells)",
                  file=sys.stderr)
            count = len(cells)
        elif count > len(cells):
            print(f"Warning: only {len(cells)} free cells, "
                  f"{len(cells)} pacgums placed instead of {count}",
                  file=sys.stderr)
            count = len(cells)
        self.gum = set(self.rand.sample(cells, count))

    def eat_gums(self) -> None:
        """Eats the pac-gum or super pac-gum on Pac-Man's cell."""
        pos = (self.pacman.x, self.pacman.y)
        if pos in self.gum:
            self.score += self.points_per_pacgum
            self.gum.discard(pos)
        if pos in self.super_gum:
            self.score += self.points_per_super_pacgum
            self.super_gum.remove(pos)
            for ghost in self.ghosts:
                ghost.edible()
        if not self.gum:
            self.end = True

    def eat_ghost(self, ghost: Ghost) -> None:
        """Eats a ghost: it goes back to its corner.

        Ghost.respawn puts it back in its corner, where it waits
        RES_DELAY frames before leaving again.

        Args:
            ghost: the edible ghost touched by Pac-Man.
        """
        self.score += self.points_per_ghost
        ghost.not_edible()
        ghost.respawn()

    def release_ghosts(self) -> None:
        """Releases the ghosts one after the other (RELEASE_DELAYS).

        At the start of the level and after a life is lost, the player
        thus has time to get ready before every ghost is chasing.
        """
        for ghost, delay in zip(self.ghosts, self.RELEASE_DELAYS):
            ghost.hold(delay)

    def respawn_all_ghosts(self) -> None:
        """Puts the non-edible ghosts back, then releases them one by one."""
        for ghost in self.ghosts:
            if not ghost.is_edible:
                ghost.respawn()
        self.release_ghosts()

    def time_left(self) -> int:
        """Returns the time left in the level, for display.

        Rounded up: the timer shows level_max_time at the start and only
        shows 0 once the time is really over.

        Returns:
            The time left, in seconds.
        """
        return (self.frame_left + FPS - 1) // FPS

    def reset_timer(self) -> None:
        """Resets the level timer to level_max_time seconds.

        The timer is counted in frames: update() is called FPS times per
        second and not at all during the pause, which therefore stops
        the timer without anything more.
        """
        self.frame_left = self.level_max_time * FPS

    def lose_life(self) -> None:
        """Removes a life and puts everyone back on their start cell.

        Pac-gums already eaten stay eaten. The game (Game) reads the
        lives again and handles the game over when none are left.
        """
        self.lives -= 1
        self.pacman.respawn()
        self.respawn_all_ghosts()

    def update(self) -> None:
        """Advances the timer, Pac-Man and the ghosts, then handles the
        contacts.

        Time over: a life is lost, everyone is put back and the timer
        restarts; nothing else moves during this frame. An eaten pac-gum
        gives its points; the level is finished (self.end) when none is
        left. A contact with a ghost removes a life and puts everyone
        back, without giving time back.

        Cheats: infinite_time freezes the timer, speed moves Pac-Man
        SPEED_MULTIPLIER times per frame, freeze_ghosts freezes the
        ghosts, invincible ignores their contacts (only theirs: the end
        of the timer still costs a life).
        """

        if not self.cheats.infinite_time:
            self.frame_left -= 1
            if self.frame_left <= 0:
                self.lose_life()
                self.reset_timer()
                return

        steps = self.SPEED_MULTIPLIER if self.cheats.speed else 1
        for _ in range(steps):
            self.pacman.update(self.maze_grid)
            self.eat_gums()

        if not self.cheats.freeze_ghosts:
            for ghost in self.ghosts:
                ghost.update(self.maze_grid)

        for ghost in self.ghosts:
            if not ghost.is_active() or not self.pacman.touches(ghost):
                continue
            if ghost.is_edible:
                self.eat_ghost(ghost)
            elif not self.cheats.invincible:
                self.lose_life()
                break

    def find_spawn(self, pos: tuple[int, int]) -> tuple[int, int]:
        """Looks for the free cell closest to a point of the maze.

        Closed cells (those of the "42") are ignored.

        Args:
            pos: cell (x, y) where the search starts.

        Returns:
            Coordinates (x, y) of the cell found, in the grid.

        Raises:
            ValueError: if no cell of the maze is free.
        """
        for distance in range(max(self.maze_width, self.maze_height)):
            for dy in range(-distance, distance + 1):
                for dx in range(-distance, distance + 1):
                    x = pos[0] + dx
                    y = pos[1] + dy
                    if (x < 0 or x >= self.maze_width
                            or y < 0 or y >= self.maze_height):
                        continue
                    if self.maze_grid[y][x] != self.CLOSED_CELL:
                        return (x, y)
        raise ValueError("no free cell to spawn an entity")

    def draw_gum(self, screen: Screen, pos: tuple[int, int],
                 image: Image) -> None:
        """Draws a pac-gum, centred in its cell.

        Args:
            screen: screen (pixel buffer) to draw on.
            pos: cell (x, y) of the pac-gum.
            image: sprite of the pac-gum or of the super pac-gum.
        """
        x_start = pos[0] * self.cell_size + self.x_offset
        y_start = pos[1] * self.cell_size + self.y_offset
        padding_x = (self.cell_size - image.width) // 2
        padding_y = (self.cell_size - image.height) // 2
        screen.draw_image(image, x_start + padding_x, y_start + padding_y)

    def draw(self, screen: Screen) -> None:
        """Draws the walls, centred on the screen, then the entities.

        Args:
            screen: screen (pixel buffer) to draw on.
        """
        cell_size = self.cell_size
        x_offset = self.x_offset
        y_offset = self.y_offset

        for y in range(self.maze_height):
            for x in range(self.maze_width):
                x_start = (x * cell_size) + x_offset
                x_end = x_start + cell_size
                y_start = (y * cell_size) + y_offset
                y_end = y_start + cell_size
                grid_value = self.maze_grid[y][x]
                if grid_value & 1:      # north
                    screen.draw_line((x_start, y_start), (x_end, y_start),
                                     DARK_BLUE)
                if grid_value & 4:      # south
                    screen.draw_line((x_start, y_end), (x_end, y_end),
                                     DARK_BLUE)
                if grid_value & 2:      # east
                    screen.draw_line((x_end, y_start), (x_end, y_end),
                                     DARK_BLUE)
                if grid_value & 8:      # west
                    screen.draw_line((x_start, y_start), (x_start, y_end),
                                     DARK_BLUE)

        for pos in self.super_gum:
            self.draw_gum(screen, pos, self.super_image)
        for pos in self.gum:
            self.draw_gum(screen, pos, self.gum_image)
        for ghost in self.ghosts:
            ghost.draw(screen, cell_size, x_offset, y_offset)
        self.pacman.draw(screen, cell_size, x_offset, y_offset)
