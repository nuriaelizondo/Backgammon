from board import Board, Move, Dice
from show import show


def bot(board: Board) -> Move:
    """Donat un tauler, retorna el 'millor' moviment possible pel jugador que li toca moure. 
    Si no hi ha moviments possibles retorna None."""

    best_move: Move|None = None
    max_socore: int = 0

    for move in board.valid_moves():
        points = score(board, move)
        if best_move == None or points > max_socore:
            max_socore = points
            best_move = move

    if best_move is None:
        best_move = Move([])
    return best_move

def score(board: Board, move: Move) -> int:
    """"""
    player = board.current()
    assert player is not None
    final_board = board.play(move)
    
    if player == 0:
        bar_op = final_board.bar(1)
    else:
        bar_op = final_board.bar(0)

    blots = 0  # fitxes soles
    pip_count = 0 # moviments que falten per fer
    cells = final_board.cells()
    off = final_board.off(player)

    for i in range(len(cells)):
        if cells[i] > 0:
            pip_count += (24 -i) * cells[i]

            if cells[i] == 1:
                if i >= 18:
                    blots += 150
                elif i < 8:
                    blots += 50
                else:
                    blots += 100
    
    return -blots + off*100 + 40*bar_op

def main() -> None:
    board = Board(Dice(3, 6), 2, [2, 0,0,0,0,-5,0,-3,0,0,0,5,-5,0,0,0,3,0,5,0,0,0,0,-2], 0, 0)
    board = board.flip()
    show(board)
    print("-"*10)

    moves= board.valid_moves()
    for move in moves:
        show(board.play(move).flip())
        print(score(board, move))
        print('_'*10)


    print()
    print()
    m = bot(board)
    print(m)
    board = board.flip()
    board = board.play(m)
    board = board.flip()
    show(board)

if __name__=='__main__':
    main()