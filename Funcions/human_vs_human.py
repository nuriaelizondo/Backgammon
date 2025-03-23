from board import Board, WHITE, DiceCup, Move, Jump
from show import show
import sys


def read_move2(board: Board) -> Move:
    """Donat un tauler, llegeix un moviment i aixeca una excepció si aquest no és vàlid o la entrada és incorrecte."""
    move: list[Jump] = []

    m = sys.stdin.readline()
    m = m.split()

    for i in range(0, len(m), 2):           # Convertir els moviments donats com (punt, punt) a (punt, dau)
        p1, p2 = int(m[i]), int(m[i+1])
        if p1 != -1:
            p2 = p2 -p1
            p1 -= 1

        move.append(Jump(p1, p2))

    if not board.is_valid_move(Move(jumps=move)):
        raise ValueError
    
    if m == []:
        print("No valid moves.")
    return Move(move)

def read_move(board: Board) -> Move:
    """Donat un tauler llegeix un moviment i tracta les excepcions que aquest pot causar. 
    Continua demanant un moviment fins que aquest sigui vàlid."""
    while True:
        try:
            move = read_move2(board)
            return move
        
        except ValueError:
            print("Invalid movement!\n")

        except IndexError:
            print("Error en el format d'entrada, torna a escriure-ho\n")

def main() -> None:
    """Jugar una partida de backgammon entre dos humans."""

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