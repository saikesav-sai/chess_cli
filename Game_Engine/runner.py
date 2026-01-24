from Game_Engine.Game_Rules import move_validator
from Game_Engine.Game_utils import util,common_functions
from Game_Engine.Game_Rules  import game_rules
from Game_Engine.Error_handler import error_catcher

def runner(board):

    while  not game_rules.is_check_mate(board):
        error=board.error
        # if error found in previous input
        if error.flag:
            print(error.type)
            print(error.message)

        if error:=perform_move(board,error):
            util.update_current_player(board)
        common_functions.clrscr()

    # clearing error after every move
    error.flag=False
    return util.get_winner(board)



def perform_move(board,error):
    
    util.print_board(board)
    print(f"{board.current_player}'s move")
    source_cell,distination_cell=util.take_user_input()
    
    if move_validator.is_legal_input(board,source_cell,distination_cell):
        util.update_piece_position(board,source_cell,distination_cell)
        return True
    board.error=error_catcher.Error(True,'illegal_input',f'please provide correct source cell: previous input - {source_cell},{distination_cell} ')
    return False
    
    