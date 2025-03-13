from board import Board, DiceCup, Dice
from show import show

seed = 123456
cup = DiceCup(seed)
board = Board(Dice(6,6))

show(board)
