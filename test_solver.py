import unittest
from minesweeper_solver import next_move, Solver, tk


class TestSolver(unittest.TestCase):
    def test_deductions(self):
        self.assertEqual(next_move([[1, None, None]], 1)[:2], ('flag', (0, 1)))
        self.assertEqual(next_move([[-1, 1, None, None]], 2)[:2], ('open', (0, 2)))
        self.assertIsNone(next_move([[-1, 0, None]], 1))

    def test_guess(self):
        action, cell, reason = next_move([[None, 1, None]], 1)
        self.assertEqual(action, 'open')
        self.assertIn(cell, [(0, 0), (0, 2)])
        self.assertIn('50%', reason)

    def test_controls(self):
        root = tk.Tk()
        self.addCleanup(root.destroy)
        game = Solver(root)
        game.start_game('Hard')
        game.step()
        self.assertFalse(game.first_click)
        self.assertEqual(game.moves, 1)
        game.timer = root.after(100, game.auto)
        game.setup_menu()
        self.assertIsNone(game.timer)
