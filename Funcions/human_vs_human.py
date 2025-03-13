from board import Board, WHITE, DiceCup, Move, Jump
from show import show
import yogi


def read_move() -> Move:
    """..."""
    n1 = yogi.read(int)
    f1 = yogi.read(int)
    n2 = yogi.read(int)
    f2 = yogi.read(int)
    return Move([Jump(n1, f1-n1), Jump(n2,f2-n2)])


def main() -> None:
    """..."""

    seed = 123456
    cup = DiceCup(seed)
    board = Board(cup.roll())
    show(board)
    while not board.over():
        print("White move?")
        move = read_move()
        board = board.play(move)
        board = board.next(cup.roll())
        show(board)
        if not board.over():
            print("Black move?")
            move = read_move()
            board = board.play(move)
            board = board.next(cup.roll())
            show(board)
    print(f"Winner: {'W' if board.winner() == WHITE else 'B'}")
    print(f"Seed: {seed}")

if __name__=='__main__':
    main()