from board import Dice, Board, Move, Jump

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
    """Check if dice.is_double works."""

    assert Dice(1, 1).is_double()
    assert Dice(6, 6).is_double()
    assert not Dice(1, 2).is_double()
    assert not Dice(3, 4).is_double()

def test1_is_valid_move():

    # Cas normal
    board = Board(Dice(6,1), 13, [],0,0)

    # Haver de treure fitxes de la barra
    board = Board(Dice(3,2), 13, [],0,0)

    # No hi ha moviments vàlids
    board = Board(Dice(2,5), 13, [0,-2,0,0,-3,0,0,-4,4,-1,0,3,1,0,3,-2,0,1,0,-1,2,-2,0,0],1,0)
    assert board.is_valid_move(Move([]))
    assert not board.is_valid_move(Move([Jump(11, 2), Jump(11, 5)]))
    assert not board.is_valid_move(Move([Jump(-1, 2), Jump(14, 5)]))
    assert not board.is_valid_move(Move([Jump(-1, 5), Jump(8, 2)]))

    # Intentar treure fitxes fora quan no tens totes a casa
    board = Board(Dice(4,4), 13, [],0,0)

    # Daus dobles
    board = Board(Dice(4,4), 10, [3,0,0,0,0,3,5,-1,0,1,0,0,1,0,0,0,0,0,0,-3,2,-4,-1,-1],0,0)  # Representa que ja s'ha fet flip
    assert not board.is_valid_move(Move([]))
    assert not board.is_valid_move(Move([Jump(12, 4)]))
    assert not board.is_valid_move(Move([Jump(0, 4), Jump(12,4)]))
    assert not board.is_valid_move(Move([Jump(20, 4), Jump(20, 4), Jump(6, 4), Jump(6,4)]))
    assert not board.is_valid_move(Move([Jump(7, 4), Jump(0,4), Jump(0,4), Jump(5,4)]))
    assert board.is_valid_move(Move([Jump(12, 4), Jump(5,4), Jump(5,4), Jump(5,4)]))
    assert board.is_valid_move(Move([Jump(5, 4), Jump(9,4), Jump(13,4), Jump(9,4)]))
    assert board.is_valid_move(Move([Jump(6, 4), Jump(6,4), Jump(6,4), Jump(6,4)]))
    
