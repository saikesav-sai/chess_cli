from Game_Engine.Game_utils import board_printing,user_input_handling,perform_move

def print_board(board:complex):
    board_printing.print_board(board)

def take_user_input():
   return user_input_handling.take_user_input()
    

def update_piece_position(board:compile,source_cell:str,distination_cell:str):
    perform_move.update_piece_on_board(board,source_cell,distination_cell)
    





def get_winner(board:complex):
    return change_current_player(board)

def update_current_player(board:complex):
    board.current_player=change_current_player(board)

def change_current_player(board:complex):
    if board.current_player == 'yellow':
        return 'green'
    else:
        return 'yellow'


            
def clrscr():
    import os
    os.system('cls' if os.name == 'nt' else 'clear')
