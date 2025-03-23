from board import Board, Move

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
    """Puntua un tauler donat en funció del jugador actual. Penalitza les fitxes que 
    queden soles (blots). Suma punts tenir fitxes fora i matar fitxes de l'adversari."""
    player = board.current()
    assert player is not None
    final_board = board.play(move)
    
    if player == 0:                 # Accedir a la barra de l'adversari
        bar_op = final_board.bar(1)
    else:
        bar_op = final_board.bar(0)

    blots = 0  # fitxes soles
    cells = final_board.cells()
    off = final_board.off(player)

    for i in range(len(cells)):
        if cells[i] > 0:

            if cells[i] == 1:
                if i >= 18:
                    blots += 150
                elif i < 8:
                    blots += 50
                else:
                    blots += 100
    
    return -blots + off*300 + 60*bar_op