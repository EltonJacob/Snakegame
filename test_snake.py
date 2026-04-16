"""Tests for Grid and Snake classes (should pass as-is)."""

import unittest
from grid import Grid, DIRECTIONS
from snake import Snake


class GridTest(unittest.TestCase):

    def setUp(self):
        self.grid = Grid(5, 5)

    def test_in_bounds(self):
        self.assertTrue(self.grid.in_bounds(0, 0))
        self.assertTrue(self.grid.in_bounds(4, 4))
        self.assertFalse(self.grid.in_bounds(-1, 0))
        self.assertFalse(self.grid.in_bounds(5, 0))

    def test_random_empty_cell(self):
        occupied = {(r, c) for r in range(5) for c in range(5) if not (r == 0 and c == 0)}
        cell = self.grid.random_empty_cell(occupied)
        self.assertEqual(cell, (0, 0))

    def test_no_empty_cell_raises(self):
        occupied = {(r, c) for r in range(5) for c in range(5)}
        with self.assertRaises(RuntimeError):
            self.grid.random_empty_cell(occupied)


class SnakeTest(unittest.TestCase):

    def test_initial_head(self):
        s = Snake((2, 2))
        self.assertEqual(s.head, (2, 2))
        self.assertEqual(s.length(), 1)

    def test_move_right(self):
        s = Snake((2, 2))
        s.move("RIGHT")
        self.assertEqual(s.head, (2, 3))
        self.assertEqual(s.length(), 1)

    def test_move_grows(self):
        s = Snake((2, 2))
        s.move("RIGHT", grow=True)
        self.assertEqual(s.length(), 2)
        self.assertEqual(s.head, (2, 3))

    def test_occupies(self):
        s = Snake((2, 2))
        self.assertTrue(s.occupies((2, 2)))
        self.assertFalse(s.occupies((3, 3)))

    def test_next_head(self):
        s = Snake((2, 2))
        self.assertEqual(s.next_head("UP"), (1, 2))
        self.assertEqual(s.next_head("DOWN"), (3, 2))


if __name__ == "__main__":
    unittest.main()
