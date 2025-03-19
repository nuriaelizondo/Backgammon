from board import Board, WHITE, DiceCup, Move, Jump
from show import show
import sys


def read_move(board: Board) -> Move:
    """..."""
    move: list[Jump] = []
    m = sys.stdin.readline()
    m = m.split()

    for i in range(0, len(m), 2):
        p1, p2 = int(m[i]), int(m[i+1])
        if p1 != -1:
            p2 = p2 -p1
            p1 -= 1

        move.append(Jump(p1, p2))

    if not board.is_valid_move(Move(move)):
        print("Invalid move!")
        print()
        return read_move(board)
    
    return Move(move)


def main() -> None:
    """..."""

    seed = 1004
    cup = DiceCup(seed)
    board = Board(cup.roll())
    show(board)
    while not board.over():
        print("White move?")
        move = read_move(board)
        board = board.play(move)
        board = board.next(cup.roll())
        show(board)
        if not board.over():
            print("Black move?")
            board = board.flip()
            move = read_move(board)
            board = board.play(move)
            board = board.flip()
            board = board.next(cup.roll())
            show(board)

    print(f"Winner: {'W' if board.winner() == WHITE else 'B'}")
    print(f"Seed: {seed}")

if __name__=='__main__':
    main()