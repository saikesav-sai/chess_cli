from Game_Engine.Game_Rules import move_validator
from Game_Engine.Game_utils import util,common_functions
from Game_Engine.Game_Rules  import game_rules
from Game_Engine.Error_handler import error_catcher,error_printer

def runner(board):

    while  not game_rules.is_check_mate(board):
        error=board.error

        if error.flag: # if error found in previous input
            error_printer.Print_message(error)
            if error.type == 'Abort':
                break
            board.error=error_catcher.Error() # clearing the error


        if perform_move(board,error):
            util.update_current_player(board)
        common_functions.clrscr()

    

    if game_rules.is_check_mate(board):
        print(f" {util.get_winner(board)} player WON")
        return
    
    
    return 



def perform_move(board,error):
    
    util.print_board(board)
    print(f"{board.current_player}'s move")
    input=util.take_user_input()
    print(input)
    if input == 'q': # if the user input is q raise a Abort error
        board.error=error_catcher.Error(True,'Abort','User Aborted :(')
        return True

    source_cell,distination_cell=map(str,input)
    
    if move_validator.is_legal_input(board,source_cell,distination_cell):
        util.update_piece_position(board,source_cell,distination_cell)
        return True
    board.error=error_catcher.Error(True,'illegal_input',f'please provide correct source cell: previous input - {source_cell},{distination_cell} ')
    return False
    
    