"""Игра в терминале: ход игрока, ход бота, результат."""
import argparse
import sys

import board as b
import bot

SYMBOLS = {" ": ".", "X": "X", "O": "O"}


def render(cells):
    rows = []
    for r in range(3):
        rows.append(" " + " | ".join(
            SYMBOLS[cells[r * 3 + c]] if cells[r * 3 + c] != " " else str(r * 3 + c + 1)
            for c in range(3)
        ))
    return "\n-----------\n".join(rows)


def parse_move(text, cells):
    """Возвращает индекс 0..8 или сообщение об ошибке (строка)."""
    text = text.strip()
    if not text.isdigit() or not 1 <= int(text) <= 9:
        return "Введи число от 1 до 9 (номер клетки)."
    idx = int(text) - 1
    if cells[idx] != " ":
        return "Эта клетка уже занята."
    return idx


def play(level, human="X", ask=input, say=print):
    cells = b.new_board()
    computer = b.other(human)
    turn = "X"  # X всегда ходит первым
    say("Клетки пронумерованы от 1 до 9, как на клавиатуре с цифровой частью.")
    while True:
        say("\n" + render(cells))
        if turn == human:
            move = None
            while move is None:
                answer = parse_move(ask("Твой ход: "), cells)
                if isinstance(answer, str):
                    say(answer)
                else:
                    move = answer
            cells[move] = human
        else:
            move = bot.choose(cells, computer, level)
            cells[move] = computer
            say(f"Компьютер ходит в клетку {move + 1}.")
        res = b.result(cells)
        if res:
            say("\n" + render(cells))
            say({"draw": "Ничья.", human: "Ты победил! 🎉", computer: "Компьютер победил."}[res])
            return res
        turn = b.other(turn)


def main(argv=None):
    p = argparse.ArgumentParser(description="Крестики-нолики против компьютера")
    p.add_argument("--level", choices=bot.LEVELS, default="medium", help="уровень бота")
    a = p.parse_args(argv)
    try:
        play(a.level)
    except (KeyboardInterrupt, EOFError):
        print("\nПока!")
        sys.exit(0)


if __name__ == "__main__":
    main()
