"""Display layer: the only module allowed to use pygame to draw."""
import pygame


class Image:
    """Image loaded from a file, ready to be drawn on a Screen.

    Keeps its pixels in RGB and, for each row, the non-transparent
    pieces (spans) to copy.
    """

    def __init__(self, path: str, size: tuple[int, int] | None = None) -> None:
        """Loads an image and resizes it if needed.

        Args:
            path: path of the image file (PNG).
            size: wanted size (width, height) in pixels, or None to keep
                the original size.
        """
        try:
            surface = pygame.image.load(path)
        except (FileNotFoundError, pygame.error) as e:
            raise OSError(f"cannot load image '{path}'") from e
        self.width = surface.get_width()
        self.height = surface.get_height()
        self.bytes_per_pixel = 4
        self.pixels = pygame.image.tobytes(surface, "RGBA")
        self.rgb_pixels = pygame.image.tobytes(surface, "RGB")
        if size is not None and size != (self.width, self.height):
            # resize BEFORE changing width / height:
            #                          _resize_pixels reads the original size
            self.pixels = self._resize_pixels(self.pixels, 4, size[0], size[1])
            self.rgb_pixels = self._resize_pixels(self.rgb_pixels, 3,
                                                  size[0], size[1])
            self.width = size[0]
            self.height = size[1]
        self.spans = []
        for y in range(self.height):
            row_spans = []
            start = None
            for x in range(self.width):
                alpha = self.pixels[(y * self.width + x) *
                                    self.bytes_per_pixel + 3]
                if alpha != 0 and start is None:
                    start = x
                elif alpha == 0 and start is not None:
                    row_spans.append((start, x))
                    start = None
            if start is not None:
                row_spans.append((start, self.width))
            self.spans.append(row_spans)

    def _resize_pixels(self, pixels: bytes, bytes_per_pixel: int,
                       new_width: int, new_height: int) -> bytes:
        """Resizes pixels with nearest neighbour, to any size.

        Each pixel of the new image copies the original pixel that falls
        at the same place, in proportion. Uses self.width and
        self.height, which must still be the original size when called.

        Args:
            pixels: pixels of the image, stored row by row.
            bytes_per_pixel: number of bytes per pixel (3 in RGB, 4 in
                RGBA).
            new_width: wanted width in pixels.
            new_height: wanted height in pixels.

        Returns:
            Pixels of the resized image, of size new_width x new_height.
        """
        resized = bytearray()
        for new_y in range(new_height):
            y = new_y * self.height // new_height
            row = bytearray()
            for new_x in range(new_width):
                x = new_x * self.width // new_width
                start = (y * self.width + x) * bytes_per_pixel
                row += pixels[start:start + bytes_per_pixel]
            resized += row
        return bytes(resized)


class Screen:
    """Image the size of the window, on which the whole game draws.

    Pixels are stored row by row in a bytearray, 3 bytes (R, G, B) per
    pixel. Everything is drawn into it, then put_to_window() shows it,
    like an MLX image (mlx_new_image).
    """

    def __init__(self, width: int, height: int) -> None:
        """Creates a fully black screen.

        Args:
            width: width in pixels.
            height: height in pixels.
        """
        self.width = width
        self.height = height
        self.bytes_per_pixel = 3
        self.pixel_array = bytearray((width * height) * self.bytes_per_pixel)

    def fill(self, color: tuple[int, int, int]) -> None:
        """Fills the whole screen with a colour.

        Args:
            color: colour (R, G, B).
        """
        pixel = bytes(color)
        self.pixel_array[:] = pixel * (self.width * self.height)

    def put_to_window(self, window: pygame.Surface) -> None:
        """Shows the screen in the window (like mlx_put_image_to_window).

        Args:
            window: pygame window returned by pygame.display.set_mode().
        """
        image = pygame.image.frombuffer(self.pixel_array, (self.width,
                                                           self.height), "RGB")
        window.blit(image, (0, 0))
        pygame.display.flip()

    def draw_rect(self, x: int, y: int, width: int, height: int,
                  color: tuple[int, int, int]) -> None:
        """Draws a filled rectangle.

        The part outside the screen is cut; a rectangle fully outside the
        screen is not drawn.

        Args:
            x: left edge, in pixels.
            y: top edge, in pixels.
            width: width in pixels.
            height: height in pixels.
            color: colour (R, G, B).
        """
        left = max(0, x)
        right = min(x + width, self.width)
        top = max(0, y)
        bottom = min(y + height, self.height)
        if left >= right or top >= bottom:
            return
        pixel = bytes(color)
        for row in range(top, bottom):
            start = (row * self.width + left) * self.bytes_per_pixel
            end = start + (right - left) * self.bytes_per_pixel
            self.pixel_array[start:end] = pixel * (right - left)

    def draw_line(self, start: tuple[float, float], end: tuple[float, float],
                  color: tuple[int, int, int]) -> None:
        """Draws a 1-pixel line, horizontal or vertical.

        Coordinates are rounded to the nearest pixel and both ends are
        included.

        Args:
            start: start point (x, y).
            end: end point (x, y).
            color: colour (R, G, B).

        Raises:
            ValueError: if the line is neither horizontal nor vertical.
        """
        x_start = round(start[0])
        y_start = round(start[1])
        x_end = round(end[0])
        y_end = round(end[1])
        if y_start == y_end:
            self.draw_rect(min(x_start, x_end), y_start,
                           abs(x_end - x_start) + 1, 1, color)
        elif x_start == x_end:
            self.draw_rect(x_start, min(y_start, y_end), 1,
                           abs(y_end - y_start) + 1, color)
        else:
            raise ValueError("diagonal line not supported.")

    def draw_image(self, image: Image, x: int, y: int) -> None:
        """Copies an image onto the screen, without its transparent pixels.

        Only the non-transparent pieces of each row (image.spans) are
        copied. The part outside the screen is cut.

        Args:
            image: image to draw.
            x: left edge of the image, in pixels.
            y: top edge of the image, in pixels.
        """
        for row in range(image.height):
            if y + row < 0 or y + row >= self.height:
                continue
            for start, end in image.spans[row]:
                start = max(start, -x)
                end = min(end, self.width - x)
                if start >= end:
                    continue
                src = (row * image.width + start) * self.bytes_per_pixel
                dst = (((y + row) * self.width +
                        (x + start)) * self.bytes_per_pixel)
                length = (end - start) * self.bytes_per_pixel
                self.pixel_array[dst:dst + length] = image.rgb_pixels[src:src +
                                                                      length]

    def draw_image_part(self, image: Image,
                        src_x: int, src_y: int,
                        width: int, height: int,
                        x: int, y: int) -> None:
        """Copies a rectangle of an image onto the screen, without
        transparency.

        Only the part of the image between (src_x, src_y) and
        (src_x + width, src_y + height) is drawn: the spans of each row
        are cut to the rectangle, then to the edges of the screen. Used
        for example to draw a single letter of a Font sheet.

        Args:
            image: source image (for example the font sheet).
            src_x: left edge of the rectangle in the image, in pixels.
            src_y: top edge of the rectangle in the image, in pixels.
            width: width of the rectangle, in pixels.
            height: height of the rectangle, in pixels.
            x: where to put the left edge of the rectangle on the screen,
                in pixels.
            y: where to put the top edge of the rectangle on the screen,
                in pixels.
        """
        for row in range(height):
            if y + row < 0 or y + row >= self.height:
                continue
            for start, end in image.spans[row + src_y]:
                start = max(start, src_x)
                end = min(end, src_x + width)
                start = max(start, src_x - x)
                end = min(end, src_x + self.width - x)
                if start >= end:
                    continue
                src = (((row + src_y) * image.width + start) *
                       self.bytes_per_pixel)
                dst = (((y + row) * self.width + (x + start - src_x)) *
                       self.bytes_per_pixel)
                length = (end - start) * self.bytes_per_pixel
                self.pixel_array[dst:dst + length] = image.rgb_pixels[src:src +
                                                                      length]


class Font:
    """Bitmap font: writes text from a sheet of characters.

    The sheet holds the ASCII characters FIRST_CHAR to LAST_CHAR in
    order, in COLUMNS x ROWS square cells of CELL pixels, on a
    transparent background. The colours of the sheet are copied as they
    are: a coloured sheet gives coloured text. One Font is one text
    size.
    """

    FIRST_CHAR = 32   # first character of the sheet (space)
    LAST_CHAR = 126   # last character of the sheet (~)
    COLUMNS = 16      # number of cells per row
    ROWS = 6          # number of rows
    CELL = 16         # size of a cell in the file, in pixels

    def __init__(self, path: str, scale: int) -> None:
        """Loads the sheet once, already scaled up.

        Each pixel of the sheet becomes a scale x scale square, so the
        text stays sharp.

        Args:
            path: path of the character sheet (PNG).
            scale: scale factor (1 = size of the file).
        """
        width = self.COLUMNS * self.CELL * scale
        height = self.ROWS * self.CELL * scale
        self.sheet = Image(path, (width, height))
        self.cell = self.CELL * scale

    def text_width(self, text: str) -> int:
        """Gives the width of a text once drawn, to centre it.

        Args:
            text: text to measure.

        Returns:
            Width in pixels (all the cells have the same width).
        """
        return len(text) * self.cell

    def draw_text(self, screen: Screen, text: str, x: int, y: int) -> None:
        """Writes a text on the screen, letter by letter, left to right.

        A character missing from the sheet (for example "é") is replaced
        by "?" instead of crashing the game.

        Args:
            screen: screen to write on.
            text: text to write.
            x: left edge of the text on the screen, in pixels.
            y: top edge of the text on the screen, in pixels.
        """
        for i, char in enumerate(text):
            if not self.FIRST_CHAR <= ord(char) <= self.LAST_CHAR:
                char = "?"
            index = ord(char) - self.FIRST_CHAR
            src_x = (index % self.COLUMNS) * self.cell
            src_y = (index // self.COLUMNS) * self.cell
            char_x = x + i * self.cell
            screen.draw_image_part(self.sheet,
                                   src_x, src_y,
                                   self.cell, self.cell,
                                   char_x, y)
