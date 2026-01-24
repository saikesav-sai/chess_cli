# legal moves, captures, checks, pins

def is_legal_input(board,source_cell,distination_cell):
    player=board.current_player
    player_data=getattr(board,player)

    # checking input
    if is_player_contains_source_cell(player_data,source_cell):
        return True
    else:
        return False
    
    # checking output
    
def is_player_contains_source_cell(player_data,cell):
    for key,values in  player_data.items():
        if cell in values:
            return True
    return False