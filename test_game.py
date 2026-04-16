"""Tests for Game. Part 1 tests expose the bugs; fill in Part 2 for AI tests."""

import unittest
from grid import Grid
from snake import Snake
from game import Game, GameState


def make_game(snake_pos=(4, 4), direction="RIGHT", food=(4, 6), rows=8, cols=8):
    grid = Grid(rows, cols)
    snake = Snake(snake_pos, direction)
    return Game(grid, snake, food)


class GameBugTests(unittest.TestCase):
    """Part 1 — these tests expose the bugs in game.py."""

    def test_snake_grows_on_eating(self):
        """After eating food, the snake should be 1 cell longer."""
        game = make_game(snake_pos=(4, 4), direction="RIGHT", food=(4, 5))
        initial_length = game.snake.length()
        game.step("RIGHT")  # moves head to (4,5) which is food
        self.assertEqual(game.snake.length(), initial_length + 1,
                         "Snake should grow by 1 after eating food")

    def test_score_increments_on_eating(self):
        game = make_game(snake_pos=(4, 4), direction="RIGHT", food=(4, 5))
        game.step("RIGHT")
        self.assertEqual(game.score, 1)

    def test_self_collision_causes_loss(self):
        """Snake running into its own body should lose."""
        grid = Grid(8, 8)
        snake = Snake((4, 4), "RIGHT")
        # Create a snake body manually
        snake.move("RIGHT", grow=True)   # head: (4,5), body: [(4,5),(4,4)]
        snake.move("DOWN", grow=True)    # head: (5,5), body: [(5,5),(4,5),(4,4)]
        snake.move("LEFT", grow=True)    # head: (5,4), body: [(5,4),(5,5),(4,5),(4,4)]
        game = Game(grid, snake, food=(0, 0))
        state = game.step("UP")  # head goes to (4,4) which is body
        self.assertEqual(state, GameState.LOST,
                         "Should lose when snake runs into own body")

    def test_wall_collision_causes_loss(self):
        game = make_game(snake_pos=(0, 0), direction="LEFT", food=(5, 5))
        state = game.step("LEFT")  # moves to (0,-1) out of bounds
        self.assertEqual(state, GameState.LOST)

    def test_no_false_self_collision(self):
        """Moving normally should not trigger self-collision."""
        game = make_game(snake_pos=(4, 4), direction="RIGHT", food=(4, 7))
        state = game.step("RIGHT")
        self.assertEqual(state, GameState.PLAYING)


class AIPlayerTest(unittest.TestCase):
    """Part 2 — implement AIPlayer then fill in these tests."""

    def test_ai_returns_valid_direction(self):
        """AI must return one of the 4 valid directions."""
        from player import AIPlayer
        game = make_game()
        player = AIPlayer()
        move = player.choose_move(game.snake, game.grid, game.food)
        self.assertIn(move, ("UP", "DOWN", "LEFT", "RIGHT"))

    def test_ai_doesnt_walk_into_wall(self):
        """AI should not return a move that immediately hits a wall."""
        from player import AIPlayer
        game = make_game(snake_pos=(0, 0), direction="RIGHT", food=(7, 7))
        player = AIPlayer()
        move = player.choose_move(game.snake, game.grid, game.food)
        # From (0,0), UP and LEFT would be out of bounds
        self.assertNotIn(move, ("UP", "LEFT"))

    def test_ai_reaches_food_eventually(self):
        """AI should score at least 1 point on a 6x6 grid within 100 steps."""
        from player import AIPlayer
        grid = Grid(6, 6)
        snake = Snake((3, 3), "RIGHT")
        game = Game(grid, snake, (0, 0))
        player = AIPlayer()
        for _ in range(100):
            if game.is_game_over():
                break
            move = player.choose_move(game.snake, game.grid, game.food)
            if move is None:
                break
            game.step(move)
        self.assertGreater(game.score, 0, "AI should score at least once in 100 steps")


if __name__ == "__main__":
    unittest.main()
