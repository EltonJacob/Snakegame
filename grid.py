"""Grid class — complete and working."""

from enum import Enum
from typing import Tuple, List
import random


class Cell(Enum):
    EMPTY = "."
    FOOD = "F"
    SNAKE = "S"
    HEAD = "H"
    WALL = "#"


class Grid:
    """A rectangular game grid."""

    def __init__(self, rows: int, cols: int):
        self.rows = rows
        self.cols = cols

    def in_bounds(self, row: int, col: int) -> bool:
        return 0 <= row < self.rows and 0 <= col < self.cols

    def random_empty_cell(self, occupied: set) -> Tuple[int, int]:
        """Return a random cell not in the occupied set."""
        candidates = [
            (r, c)
            for r in range(self.rows)
            for c in range(self.cols)
            if (r, c) not in occupied
        ]
        if not candidates:
            raise RuntimeError("No empty cells available")
        return random.choice(candidates)

    def __str__(self) -> str:
        return f"Grid({self.rows}x{self.cols})"


DIRECTIONS = {
    "UP":    (-1, 0),
    "DOWN":  (1, 0),
    "LEFT":  (0, -1),
    "RIGHT": (0, 1),
}

OPPOSITE = {
    "UP": "DOWN", "DOWN": "UP",
    "LEFT": "RIGHT", "RIGHT": "LEFT",
}
