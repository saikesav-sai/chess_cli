import Board.Pieces.pieces as pieces
import Game_Engine.static_variables as static_variables
from Game_Engine.Game_utils import common_functions
from Game_Engine.Error_handler import error_catcher
class Board:

    
    yellow=pieces.yellow
    green=pieces.green
    piece_ref=static_variables.piece_ref
    col_ref=static_variables.col_ref
    row_ref=static_variables.row_ref
    current_player='yellow'
    error=error_catcher.Error()
    state='palying'
    def __init__(self):
        for i in range(8):
           self.yellow['pawn'][i]=common_functions.index_to_cell(2,i)
        self.yellow['rook']=['a1','h1']
        self.yellow['bishop']=['b1','g1']
        self.yellow['knight']=['c1','f1']
        self.yellow['king']=['d1']
        self.yellow['queen']=['e1']

        for i in range(8):
            self.green['pawn'][i]=common_functions.index_to_cell(7,i)
        self.green['rook']=['a8','h8']
        self.green['bishop']=['b8','g8']
        self.green['knight']=['c8','f8']
        self.green['king']=['d8']
        self.green['queen']=['e8']

def build_board(self):
    return Board()