from board import Board, DiceCup, Dice
from show import show
from human_vs_human import read_move


seed = 123456
cup = DiceCup(seed)
board = Board(Dice(3,2))
board = Board(Dice(6,6), 1, [-1,-2,-3,-5,-3,-1,0,0,0,0,0,0,0,0,0,0,1,1,6,2,2,0,0,1], 0, 0)
show(board)

for move in board.valid_moves():
    print(move)

'''
board = board.flip()
move = read_move(board)
board = board.play(move)
board = board.flip()
show(board)
'''