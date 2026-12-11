"""Логика поля 3x3 без вывода и без ввода."""

LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]


def new_board():
    return [" "] * 9


def free_cells(board):
    return [i for i, c in enumerate(board) if c == " "]


def winner(board):
    """Возвращает 'X', 'O' или None."""
    for a, b, c in LINES:
        if board[a] != " " and board[a] == board[b] == board[c]:
            return board[a]
    return None


def is_full(board):
    return " " not in board


def result(board):
    """'X', 'O', 'draw' или None, если партия идёт."""
    w = winner(board)
    if w:
        return w
    if is_full(board):
        return "draw"
    return None


def other(mark):
    return "O" if mark == "X" else "X"


def best_moves(board, mark):
    """Все лучшие ходы для mark (минимакс). Так бот на сложном уровне не проигрывает."""
    opp = other(mark)
    scores = {}
    for i in free_cells(board):
        board[i] = mark
        scores[i] = _minimax(board, opp, mark, 1)
        board[i] = " "
    top = max(scores.values())
    return [i for i, s in scores.items() if s == top]


def _minimax(board, turn, me, depth):
    res = result(board)
    if res == me:
        return 10 - depth
    if res == other(me):
        return depth - 10
    if res == "draw":
        return 0
    values = []
    for i in free_cells(board):
        board[i] = turn
        values.append(_minimax(board, other(turn), me, depth + 1))
        board[i] = " "
    return max(values) if turn == me else min(values)
