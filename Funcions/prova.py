from board import Board, DiceCup, Dice
from show import show
from human_vs_human import read_move
 
 
seed = 123456
cup = DiceCup(seed)
board = Board(Dice(3,4), 31, [0,0,-2,-2,-1,-10,0,0,0,0,0,0,0,0,0,0,1,1,6,2,2,0,0,1], 1, 0)
show(board)

move = read_move(board)
board = board.play(move)
show(board)
