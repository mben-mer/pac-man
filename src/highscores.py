"""Highscores: loading, validation and saving of the top 10."""
import json
import sys
from typing import TypeGuard


class Highscores:
    """Top 10 scores (name, score), loaded from a JSON file.

    The expected file looks like
    {"highscores": [{"name": ..., "score": ...}]} (key FILE_KEY).
    Entries are kept in self.entries, sorted from the highest to the
    lowest score. The same name may appear several times.
    """

    FILE_KEY = "highscores"
    MAX_ENTRIES = 10
    NAME_MAX_LENGTH = 10
    MAX_SCORE = 99_999_999

    def __init__(self, path: str) -> None:
        """Loads the highscores as soon as the object is created.

        Args:
            path: path of the highscores JSON file.
        """
        self.path: str = path
        self.entries: list[tuple[str, int]] = []
        self.load()

    @staticmethod
    def is_valid_name(name: object) -> TypeGuard[str]:
        """Tells whether a value is a valid name (read or typed).

        Valid: a string of at most NAME_MAX_LENGTH characters, made of
        ASCII letters, digits and spaces, not only spaces.

        Args:
            name: value to check, of any type.

        Returns:
            True if it is a valid name (mypy then knows it is a str).
        """
        if isinstance(name, str):
            if not name.strip():
                return False
            if not 1 <= len(name) <= Highscores.NAME_MAX_LENGTH:
                return False
            for c in name:
                if not ((c.isascii() and c.isalnum()) or c == " "):
                    return False
            return True
        return False

    @staticmethod
    def _is_valid_score(score: object) -> TypeGuard[int]:
        """Tells whether a value is a valid score.

        Valid: an integer between 0 and MAX_SCORE. Booleans are refused
        (in Python, True and False are also ints).

        Args:
            score: value to check, of any type.

        Returns:
            True if it is a valid score (mypy then knows it is an int).
        """
        if isinstance(score, int) and not isinstance(score, bool):
            if 0 <= score <= Highscores.MAX_SCORE:
                return True
        return False

    def _sort_and_trim(self) -> None:
        """Sorts by decreasing score and keeps the first MAX_ENTRIES.

        The sort is stable: with equal scores, the oldest entry stays
        first.
        """
        self.entries.sort(key=lambda entry: entry[1], reverse=True)
        self.entries = self.entries[:self.MAX_ENTRIES]

    def load(self) -> None:
        """Reads the file and keeps the 10 best valid entries.

        Never crashes: a missing file leaves the list empty without a
        message; an unreadable file, invalid JSON or a wrong structure
        leaves the list empty with a warning on stderr. An invalid entry
        (name or score) is skipped, the others are kept.
        """
        try:
            with open(self.path) as file:
                data = json.load(file)
        except FileNotFoundError:
            return
        except (OSError, ValueError) as e:
            print(f"Warning: {e}", file=sys.stderr)
            return
        if not isinstance(data, dict):
            print("Warning: invalid highscore file format, "
                  "highscores ignored", file=sys.stderr)
            return
        if not isinstance(data.get(self.FILE_KEY), list):
            print("Warning: invalid highscore file format, "
                  "highscores ignored", file=sys.stderr)
            return
        for entry in data[self.FILE_KEY]:
            if not isinstance(entry, dict):
                continue
            name = entry.get("name")
            score = entry.get("score")
            if not (self.is_valid_name(name) and self._is_valid_score(score)):
                continue
            self.entries.append((name, score))
        self._sort_and_trim()

    def add(self, name: str, score: int) -> None:
        """Adds a score to the ranking, then sorts and trims it again.

        A score above MAX_SCORE is capped (arcade counter). An invalid
        entry (name or score) is ignored. A score too low for the top is
        added, then removed right away by the trim. Does not save: call
        save() afterwards.

        Args:
            name: name of the player.
            score: score of the game.
        """
        score = min(score, self.MAX_SCORE)
        if not (self.is_valid_name(name) and self._is_valid_score(score)):
            return
        self.entries.append((name, score))
        self._sort_and_trim()

    def save(self) -> None:
        """Writes the ranking to the JSON file (created if missing).

        Never crashes: if writing fails (permissions, full disk, invalid
        path), a warning is printed on stderr.
        """
        saved_entries = [{"name": name, "score": score}
                         for name, score in self.entries]
        data = {self.FILE_KEY: saved_entries}
        try:
            with open(self.path, "w") as file:
                json.dump(data, file, indent=4)
        except OSError as e:
            print(f"Warning: {e}", file=sys.stderr)
