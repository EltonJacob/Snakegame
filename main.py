"""Simulation runner for the Snake game."""

from grid import Grid
from snake import Snake
from game import Game
from player import AIPlayer


def main():
    print("=== Snake Game Demo ===\n")

    grid = Grid(rows=8, cols=8)
    snake = Snake(start=(4, 4), direction="RIGHT")
    food = (2, 2)

    game = Game(grid, snake, food)
    player = AIPlayer()

    print("Initial state:")
    print(game.render())
    print(f"Score: {game.score}\n")

    max_steps = 200
    for step in range(max_steps):
        move = player.choose_move(game.snake, game.grid, game.food)
        if move is None:
            print("AI returned None — not implemented yet!")
            break

        state = game.step(move)
        if step % 10 == 0 or game.is_game_over():
            print(f"Step {step+1} | Move: {move} | Score: {game.score} | State: {state}")
            if game.is_game_over():
                print(game.render())
                break

    print(f"\nFinal score: {game.score}")
    print(f"Final state: {game.state}")


if __name__ == "__main__":
    main()
