def update_piece_on_board(board:compile,source_cell:str,distination_cell:str):
    player=board.current_player
    player_data=getattr(board,player)
    piece_type,positon=get_piece_type(player_data,source_cell)
    player_data[piece_type][int(positon)]=distination_cell

def get_piece_type(player_data,cell):
    for key,values in  player_data.items():
        if cell in values:
            return key, values.index(cell)