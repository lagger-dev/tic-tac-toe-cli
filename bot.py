"""Ходы компьютера. Три уровня: лёгкий, средний и сложный (нельзя выиграть)."""
import random

import board as b

LEVELS = ("easy", "medium", "hard")


def choose(cells, mark, level, rng=random):
    free = b.free_cells(cells)
    if not free:
        return None
    if level == "easy":
        return rng.choice(free)
    if level == "medium":
        # средний: сначала выигрывает или блокирует, иначе случайный ход
        for candidate in free:
            cells[candidate] = mark
            won = b.winner(cells) == mark
            cells[candidate] = " "
            if won:
                return candidate
        opp = b.other(mark)
        for candidate in free:
            cells[candidate] = opp
            blocks = b.winner(cells) == opp
            cells[candidate] = " "
            if blocks:
                return candidate
        return rng.choice(free)
    if level == "hard":
        return rng.choice(b.best_moves(cells, mark))
    raise ValueError(f"неизвестный уровень: {level}")
