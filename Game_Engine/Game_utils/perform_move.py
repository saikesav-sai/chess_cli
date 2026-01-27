from Game_Engine.Game_utils import common_functions

def update_piece_on_board(board:compile,source_cell:str,distination_cell:str):
    # variables
    player_name=board.current_player
    player_data=getattr(board,player_name)
    piece_type,positon=get_piece_type(player_data,source_cell)

    if common_functions.is_cell_occupied(distination_cell,board):
        common_functions.remove_piece_at_cell(distination_cell,board) # capturing the piece

    player_data[piece_type][int(positon)]=distination_cell

def get_piece_type(player_data,cell):
    for key,values in  player_data.items():
        if cell in values:
            return key, values.index(cell)