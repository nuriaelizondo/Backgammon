from board import Dice, Board, Move, Jump, WHITE, BLACK

def test_dice_is_valid():
    """Check if dice.is_valid works."""

    assert Dice(1, 1).is_valid()
    assert Dice(6, 6).is_valid()
    assert Dice(1, 6).is_valid()
    assert Dice(6, 1).is_valid()
    assert not Dice(0, 1).is_valid()
    assert not Dice(1, 0).is_valid()
    assert not Dice(7, 1).is_valid()
    assert not Dice(1, 7).is_valid()


def test_dice_is_double():
    """Comprova si dice.is_double funciona."""

    assert Dice(1, 1).is_double()
    assert Dice(6, 6).is_double()
    assert not Dice(1, 2).is_double()
    assert not Dice(3, 4).is_double()

def test_is_valid_move():
    """Comprova si is_valid_move funciona, i en coseqüència, també si funcionen 
    les funcions sobre les quals es recolza.
    Alerta: quan és el torn del jugador negre (torn parell) es considera que ja s'ha 'fet flip'.
    """

    # Matar fitxes adversari
    board = Board(Dice(6,1), 32, [-3,-4,0,-4,0,0,0,0,0,0,-1,0,0,3,0,0,-2,3,3,-1,2,4,0,0],0,0)
    assert board.is_valid_move(Move([Jump(13, 6), Jump(19, 1)]))
    assert board.is_valid_move(Move([Jump(13, 1), Jump(14, 6)]))
    assert board.is_valid_move(Move([Jump(18, 1), Jump(13, 6)]))

    # Haver de treure fitxes de la barra
    board = Board(Dice(3,2), 27, [0,-2,-1,-1,-1,-1,1,-1,0,0,0,0,0,0,0,0,1,0,5,0,0,4,2,0],1,0)
    assert board.is_valid_move(Move([Jump(-1, 3), Jump(2, 2)]))
    assert board.is_valid_move(Move([Jump(-1, 3), Jump(18, 2)]))
    assert not board.is_valid_move(Move([Jump(-1, 2), Jump(6,3)]))
    assert not board.is_valid_move(Move([Jump(16, 2), Jump(6,3)]))

    # No hi ha moviments vàlids
    board = Board(Dice(2,5), 13, [0,-2,0,0,-3,0,0,-4,4,-1,0,3,1,0,3,-2,0,1,0,-1,2,-2,0,0],1,0)
    assert board.is_valid_move(Move([]))
    assert not board.is_valid_move(Move([Jump(11, 2), Jump(11, 5)]))
    assert not board.is_valid_move(Move([Jump(-1, 2), Jump(14, 5)]))
    assert not board.is_valid_move(Move([Jump(-1, 5), Jump(8, 2)]))

    # Intentar treure fitxes fora quan no tens totes a casa
    board = Board(Dice(2,4), 48, [0,-5,0,-4,-5,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,1,4,2],0,0)
    assert board.is_valid_move(Move([Jump(12, 2), Jump(14, 4)]))
    assert board.is_valid_move(Move([Jump(21, 2), Jump(12, 4)]))
    assert not board.is_valid_move(Move([Jump(21, 4), Jump(22, 2)]))
    assert not board.is_valid_move(Move([Jump(23, 2), Jump(23, 4)]))

    # Sí poder treure fitxes fora
    board = Board(Dice(2,4), 48, [0,-5,0,-4,-5,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,5,2],0,0)
    assert board.is_valid_move(Move([Jump(22, 2), Jump(21, 4)]))
    assert not board.is_valid_move(Move([Jump(22, 2), Jump(22, 4)]))

    # Daus dobles
    board = Board(Dice(4,4), 10, [3,0,0,0,0,3,5,-1,0,1,0,0,1,0,0,0,0,0,0,-3,2,-4,-1,-1],0,0)
    assert not board.is_valid_move(Move([]))
    assert not board.is_valid_move(Move([Jump(12, 4)]))
    assert not board.is_valid_move(Move([Jump(0, 4), Jump(12,4)]))
    assert not board.is_valid_move(Move([Jump(20, 4), Jump(20, 4), Jump(6, 4), Jump(6,4)]))
    assert not board.is_valid_move(Move([Jump(7, 4), Jump(0,4), Jump(0,4), Jump(5,4)]))
    assert board.is_valid_move(Move([Jump(12, 4), Jump(5,4), Jump(5,4), Jump(5,4)]))
    assert board.is_valid_move(Move([Jump(5, 4), Jump(9,4), Jump(13,4), Jump(9,4)]))
    assert board.is_valid_move(Move([Jump(6, 4), Jump(6,4), Jump(6,4), Jump(6,4)]))

 
def test_play():
    """Comprova si play funciona correctament."""
    board = Board(Dice(6,1), 32, [-3,-4,0,-4,0,0,0,0,0,0,-1,0,0,3,0,0,-2,3,3,-1,2,4,0,0],0,0)
    played_board = board.play(Move([Jump(13, 6), Jump(19, 1)]))
    assert played_board.cells() == [-3,-4,0,-4,0,0,0,0,0,0,-1,0,0,2,0,0,-2,3,3,0,3,4,0,0]
    assert played_board.bar(WHITE) == 1

    board = Board(Dice(3,2), 27, [0,-2,-1,-1,-1,-1,1,-1,0,0,0,0,0,0,0,0,1,0,5,0,0,4,2,0],1,0)
    played_board = board.play(Move([Jump(-1, 3), Jump(2, 2)]))
    assert played_board.cells() == [0,-2,0,-1,1,-1,1,-1,0,0,0,0,0,0,0,0,1,0,5,0,0,4,2,0]
    assert played_board.bar(WHITE) == 0
    assert played_board.bar(BLACK) == 2

def test_winner():
    """Comprova si winner funciona correctament."""

    board = Board(Dice(4,4), 48, [0,-4,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],0,0)
    assert board.winner() == WHITE
    assert not board.winner() == BLACK

    board = Board(Dice(2,2), 47, [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,4,0,0],0,0)
    assert board.winner() == BLACK

    board = Board(Dice(2,2), 47, [0,0,0,0,-6,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,4,0,0],0,0)
    assert board.winner() == None

def test_over():
    """Comrova que si over funciona correctament."""
    board = Board(Dice(1,2), 40, [0,0,-4,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],0,0)
    assert board.over() == True

    board = Board(Dice(4,4), 48, [0,-4,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,7,0,0,0],0,0)
    assert board.over() == False

def test_off():
    """Comprova si off funciona correctament."""
    board = Board(Dice(2,1), 53, [-2,-7,0,-4,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0],0,0)
    assert board.off(WHITE) == 14
    assert board.off(BLACK) == 2

    board = Board(Dice(3,2), 27, [0,-4,-1,-1,-5,-1,2,-3,0,0,0,0,0,0,0,0,1,0,5,0,0,4,2,0],1,0)
    assert board.off(WHITE) == 0 # La fitxa que falta al tauler és la que està a la barra

def test_flip():
    """Comprova si flip funciona correctament."""
    board = Board(Dice(2,4), 48, [0,-5,0,-4,-5,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,1,4,2],0,0)
    assert board.flip().cells() == [-2,-4,-1,0,0,0,0,0,0,0,0,-1,0,0,0,0,0,0,0,5,4,0,5,0] 

def test_current():
    """Comprova si current funciona correctament."""
    board = Board(Dice(4,4), 10, [3,0,0,0,0,3,5,-1,0,1,0,0,1,0,0,0,0,0,0,-3,2,-4,-1,-1],0,0)
    assert board.current() == BLACK

    board =  board = Board(Dice(1,2), 40, [0,0,-4,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],0,0)
    assert board.current() == None