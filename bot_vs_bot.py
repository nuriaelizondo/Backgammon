from board import Board, WHITE, DiceCup
from show import show
from bot import bot

def main() -> None:
    """Jugar una partida a Backgammon d'un bot contra un altre bot."""

    seed = 123456
    cup = DiceCup(seed)
    board = Board(cup.roll())
    show(board)
    while not board.over():
        print("White move")
        move = bot(board)
        board = board.play(move)
        board = board.next(cup.roll())
        show(board)

        if not board.over():
            print("Black move")
            board = board.flip()
            move = bot(board)
            board = board.play(move)
            board = board.flip()
            board = board.next(cup.roll())
            show(board)

    print(f"Winner: {'W' if board.winner() == WHITE else 'B'}")
    print(f"Seed: {seed}")

if __name__=='__main__':
    main()
