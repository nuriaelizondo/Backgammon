from board import Board, DiceCup, Dice
from show import show
from human_vs_human import read_move
 
 
seed = 123456
cup = DiceCup(seed)
board = board = Board(Dice(2,4), 47, [0,-5,0,-4,-5,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,1,4,2],0,0)
show(board)

move = read_move(board)
board = board.play(move)
show(board)
