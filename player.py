"""You'll implement this."""

from typing import Optional, Tuple
from grid import Grid, DIRECTIONS, OPPOSITE
from snake import Snake

from collections import deque


class AIPlayer:
    """
    AI controller for the Snake game.

    Implements choose_move() which returns one of:
    "UP", "DOWN", "LEFT", "RIGHT"
    """

    def choose_move(self, snake: Snake, grid: Grid, food: Tuple[int, int]) -> str:
        """
        Return a direction for the snake to move.

        Requirements:
        - Must return a valid direction string
        - Should NOT move into a wall (out of bounds)
        - Should NOT move into the snake's own body
        - Should navigate toward food (BFS recommended)
        - Should NOT reverse direction (move to opposite of current)

        Args:
            snake: current snake state
            grid: the game grid (for bounds checking)
            food: (row, col) of the current food item

        Returns:
            A direction string: "UP", "DOWN", "LEFT", or "RIGHT"

        TODO: implement BFS-based navigation.
        """
        start = snake.head
        queue = deque([start])
        came_from = {}
        route = []
        while queue:
            pos = queue.popleft()
            if pos == food:
                route = self._reconstruct_path(came_from,start,food)
                break
            for dir_name,position in DIRECTIONS.items():
                if dir_name == OPPOSITE.get(snake.direction):
                    continue
                newX = pos[0]+position[0]
                newY = pos[1]+position[1]
                new_pos = (newX,newY)
                if grid.in_bounds(newX,newY) and new_pos not in list(snake.body)[:-1] and new_pos not in came_from:
                    queue.append(new_pos)
                    came_from[new_pos]=pos


        if len(route)>1:
            next_pos = route[1]
            for dir_name,delta in DIRECTIONS.items():
                if (snake.head[0]+delta[0],snake.head[1]+delta[1])==next_pos:
                    return dir_name
        safe = self._safe_moves(snake,grid)

        return safe[0] if safe else "UP"

    def _reconstruct_path(self,came_from,start,end)->list:
        path = []
        current = end
        while current != start:
            path.append(current)
            current=came_from[current]
        path.append(start)
        path.reverse()
        return path

    def _safe_moves(self, snake: Snake, grid: Grid) -> list:
        """
        Return all directions that don't immediately kill the snake.
        Excludes reverse direction, walls, and self-collision.

        TODO: implement this helper.
        """
        pos = snake.head
        positions = []
        for dir_name,delta in DIRECTIONS.items():
            if dir_name == OPPOSITE.get(snake.direction):
                continue
            (newX,newY) = (pos[0]+delta[0],pos[1]+delta[1])
            if grid.in_bounds(newX,newY) and (newX,newY) not in list(snake.body)[:-1]:
                positions.append(dir_name)
        return positions

