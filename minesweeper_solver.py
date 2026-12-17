"""Solver for the existing board. None is hidden, -1 is a player's flag."""
from collections import defaultdict
from random import choice
import tkinter as tk
from minesweeper_game import Minesweeper


def next_move(view, mines):
    cells = {(r, c): value for r, row in enumerate(view) for c, value in enumerate(row)}
    hidden = {p for p, value in cells.items() if value is None}
    left = mines - sum(value == -1 for value in cells.values())
    if not hidden or not 0 <= left <= len(hidden):
        return None
    scores = defaultdict(list)
    safe, forced = set(), set()
    if left == 0:
        safe.update(hidden)
    elif left == len(hidden):
        forced.update(hidden)
    for (r, c), clue in cells.items():
        if clue is None or clue < 0:
            continue
        around = {(r+i, c+j) for i in (-1, 0, 1) for j in (-1, 0, 1)} - {(r, c)}
        unknown = around & hidden
        remaining = clue - sum(cells.get(p) == -1 for p in around)
        if not 0 <= remaining <= len(unknown):
            return None
        if remaining == 0:
            safe.update(unknown)
        elif remaining == len(unknown):
            forced.update(unknown)
        else:
            for p in unknown:
                scores[p].append(remaining / len(unknown))
    if safe & forced or len(forced) > left or len(hidden - safe) < left:
        return None
    if safe:
        return 'open', min(safe), 'Safe given current flags'
    if forced:
        return 'flag', min(forced), 'Required by the mine count'
    risk = {p: sum(scores[p])/len(scores[p]) if scores[p] else left/len(hidden) for p in hidden}
    low = min(risk.values())
    return 'open', choice([p for p in hidden if risk[p] == low]), f'Guess, estimated risk {low:.0%}'


class Solver(Minesweeper):
    timer = None

    def stop(self):
        if self.timer is not None:
            self.root.after_cancel(self.timer)
            self.timer = None

    def setup_menu(self):
        self.stop()
        super().setup_menu()

    def start_game(self, difficulty):
        self.stop()
        super().start_game(difficulty)
        self.moves = 0
        bar = tk.Frame(self.root)
        bar.pack(side='bottom')
        for label, callback in [('Step', self.step), ('Auto Solve', self.auto), ('Stop', self.stop)]:
            tk.Button(bar, text=label, command=callback).pack(side='left')
        self.message = tk.Label(bar, text='Manual play or solver')
        self.message.pack(side='left')

    def step(self):
        self.stop()
        if self.game_over:
            return False
        view = [[-1 if self.flagged[r][c] else self.board[r][c] if self.revealed[r][c] else None
                 for c in range(self.cols)] for r in range(self.rows)]
        move = next_move(view, self.num_mines)
        if not move:
            self.message.config(text='Check your flags')
            return False
        action, (r, c), reason = move
        if self.first_click:
            reason = 'Safe first move'
        self.moves += 1
        self.message.config(text=f'{self.moves}. {action} ({r+1}, {c+1}) · {reason}')
        (self.right_click if action == 'flag' else self.left_click)(r, c)
        return not self.game_over

    def auto(self):
        if self.step():
            self.timer = self.root.after(100, self.auto)


if __name__ == '__main__':
    root = tk.Tk()
    root.minsize(600, 500)
    Solver(root)
    root.mainloop()
