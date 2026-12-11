import random
import unittest
import board as b
import bot


class BoardTests(unittest.TestCase):
    def test_row_win(self):
        cells = ["X", "X", "X", " ", "O", "O", " ", " ", " "]
        self.assertEqual(b.result(cells), "X")

    def test_diagonal_win(self):
        cells = ["O", "X", " ", "X", "O", " ", " ", "X", "O"]
        self.assertEqual(b.result(cells), "O")

    def test_draw(self):
        cells = ["X", "O", "X", "X", "O", "O", "O", "X", "X"]
        self.assertEqual(b.result(cells), "draw")

    def test_in_progress(self):
        self.assertIsNone(b.result(b.new_board()))


class BotTests(unittest.TestCase):
    def test_medium_takes_win(self):
        cells = ["O", "O", " ", "X", "X", " ", " ", " ", " "]
        self.assertEqual(bot.choose(cells, "O", "medium"), 2)

    def test_medium_blocks(self):
        cells = ["X", "X", " ", "O", " ", " ", " ", " ", " "]
        self.assertEqual(bot.choose(cells, "O", "medium"), 2)

    def test_hard_never_loses(self):
        """Перебираем все ходы игрока X. Сложный бот (O) должен ни разу не проиграть."""
        losses = 0

        def walk(cells, turn):
            nonlocal losses
            res = b.result(cells)
            if res:
                if res == "X":
                    losses += 1
                return
            if turn == "X":
                for i in b.free_cells(cells):
                    cells[i] = "X"
                    walk(cells, "O")
                    cells[i] = " "
            else:
                for i in b.best_moves(cells, "O"):
                    cells[i] = "O"
                    walk(cells, "X")
                    cells[i] = " "

        walk(b.new_board(), "X")
        self.assertEqual(losses, 0)

    def test_easy_makes_legal_moves(self):
        rng = random.Random(3)
        cells = b.new_board()
        for _ in range(4):
            m = bot.choose(cells, "O", "easy", rng)
            self.assertEqual(cells[m], " ")
            cells[m] = "O"

    def test_no_moves_returns_none(self):
        self.assertIsNone(bot.choose(["X"] * 9, "O", "hard"))


if __name__ == "__main__":
    unittest.main()
