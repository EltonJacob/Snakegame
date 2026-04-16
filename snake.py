"""Snake class — complete and working."""

from collections import deque
from typing import Tuple, Deque, Set
from grid import DIRECTIONS


class Snake:
    """
    Represents the snake as a deque of (row, col) positions.
    Index 0 = head, last index = tail.
    """

    def __init__(self, start: Tuple[int, int], direction: str = "RIGHT"):
        self._body: Deque[Tuple[int, int]] = deque([start])
        self._direction = direction

    @property
    def head(self) -> Tuple[int, int]:
        return self._body[0]

    @property
    def direction(self) -> str:
        return self._direction

    @property
    def body(self) -> Deque[Tuple[int, int]]:
        return self._body

    def body_set(self) -> Set[Tuple[int, int]]:
        return set(self._body)

    def length(self) -> int:
        return len(self._body)

    def next_head(self, direction: str) -> Tuple[int, int]:
        """Return the position the head would move to in the given direction."""
        dr, dc = DIRECTIONS[direction]
        r, c = self.head
        return (r + dr, c + dc)

    def move(self, direction: str, grow: bool = False) -> None:
        """
        Move the snake in the given direction.
        If grow=True, do not remove the tail (snake gets longer).
        """
        new_head = self.next_head(direction)
        self._body.appendleft(new_head)
        if not grow:
            self._body.pop()
        self._direction = direction

    def occupies(self, pos: Tuple[int, int]) -> bool:
        return pos in self._body
