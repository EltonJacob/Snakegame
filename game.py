"""
Game controller — has 2 bugs. Find and fix them.

Bug 1: Snake doesn't grow when it eats food.
Bug 2: Self-collision check compares wrong position.
"""

from typing import Optional, Tuple
from grid import Grid, DIRECTIONS, OPPOSITE
from snake import Snake


class GameState:
    WON = "won"
    LOST = "lost"
    PLAYING = "playing"


class Game:
    """Manages a Snake game session."""

    def __init__(self, grid: Grid, snake: Snake, food: Tuple[int, int]):
        self.grid = grid
        self.snake = snake
        self.food = food
        self.state = GameState.PLAYING
        self.score = 0

    def step(self, direction: str) -> str:
        """
        Advance the game by one step in the given direction.
        Returns the new game state: "playing", "won", or "lost".
        """
        if self.state != GameState.PLAYING:
            return self.state

        # Prevent 180-degree reversal
        if direction == OPPOSITE.get(self.snake.direction):
            direction = self.snake.direction

        next_pos = self.snake.next_head(direction)

        # Check wall collision
        if not self.grid.in_bounds(*next_pos):
            self.state = GameState.LOST
            return self.state

        # Check self-collision
        # BUG 2: should check next_pos against body (excluding tail since tail will move)
        body_without_tail = list(self.snake.body)[1:]
        if next_pos in body_without_tail:  # BUG: checking head instead of next_pos
            self.state = GameState.LOST
            return self.state

        # Move
        ate_food = (next_pos == self.food)
        grow = False
        if not ate_food:
            self.snake.move(direction, False)  # BUG 1: always grow=False
        elif ate_food:
            self.snake.move(direction, True)
            self.score += 1
            occupied = self.snake.body_set()
            if len(occupied) == self.grid.rows * self.grid.cols:
                self.state = GameState.WON
            else:
                self.food = self.grid.random_empty_cell(occupied)

        return self.state

    def is_game_over(self) -> bool:
        return self.state in (GameState.WON, GameState.LOST)

    def render(self) -> str:
        """Return a string visualization of the current grid."""
        grid = [["." for _ in range(self.grid.cols)] for _ in range(self.grid.rows)]
        for i, (r, c) in enumerate(self.snake.body):
            grid[r][c] = "H" if i == 0 else "S"
        fr, fc = self.food
        grid[fr][fc] = "F"
        return "\n".join(" ".join(row) for row in grid)
