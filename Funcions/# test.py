from board import Board, WHITE, DiceCup, Move, Jump, Dice # type: ignore #################

def test_validate_moves(seed: int | None, dice: None | Dice):
    """Check if board.valid_moves works, give a seed or a concrete dice NOT BOTH"""

    if seed is None:
        assert dice
    else:    
        cup = DiceCup(seed)
        dice = cup.roll()

    board = Board(dice)
    print("Seed", seed, "and", dice)

    sorted_moves = sorted(
    board.valid_moves(),
    key=lambda move: [(jump.point, jump.pips) for jump in move.jumps]  # Ordena por todos los jumps
)
    
    for i, move in enumerate(sorted_moves):
        print(f'{i} -', end=" ")
        for jump in move.jumps:
            print(jump.point + 1, jump.pips, end=" ") # Suma 1 para tener posiciones 1-24
        print()
    print()

if __name__ == "__main__":
    test_validate_moves(seed=123456, dice = None)
    test_validate_moves(seed=7654321, dice = None)
    test_validate_moves(seed=4444, dice = None)
    test_validate_moves(seed=None, dice=Dice(die1=4, die2=4))