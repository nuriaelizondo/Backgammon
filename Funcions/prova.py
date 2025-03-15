from board import Board, DiceCup, Dice
from show import show
from human_vs_human import read_move


seed = 123456
cup = DiceCup(seed)
board = Board(Dice(3,2))
board = Board(Dice(3,2), 32, [0,0,-1,-2,-1,-10,0,0,0,0,0,0,0,0,0,0,1,1,8,2,2,0,0,1], 0, 0)
show(board)
board = board.flip()
move = read_move(board)
board = board.play(move)
board = board.flip()
show(board)
