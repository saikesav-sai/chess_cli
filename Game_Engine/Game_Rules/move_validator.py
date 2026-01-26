# legal moves, captures, checks, pins
from Game_Engine import static_variables
from Game_Engine.Game_Rules.possible_position import Possible_Position


def is_legal_move(board,source_cell,distination_cell):
    player=board.current_player
    player_data=getattr(board,player)

    if not getattr(board,board.current_player+"_possible_positions"): # sets possible positions if not set
        Possible_Position(board)

    piece_index=-1
    piece_type=''
    Possible_positions=[]

    for type,pieces in player_data.items():
        for piece in pieces:
            if piece==source_cell:
                piece_index=pieces.index(piece)
                piece_type=type
                break
        if piece_index!=-1:
            break

    if _in_bounds(source_cell) and _in_bounds(distination_cell):
        if is_cell_belongs_to_current_player(player_data,source_cell):
            Possible_positions=getattr(board,board.current_player+"_possible_positions")[piece_type][piece_index]['moves'] + getattr(board,board.current_player+"_possible_positions")[piece_type][piece_index]['captures']
            if distination_cell in Possible_positions: # legal move
                return True
            
    return False
    
def is_cell_belongs_to_current_player(player_data,cell):
    for key,values in  player_data.items():
        if cell in values:
            return True
    return False


def _in_bounds(cell:str):
    alphs_part=cell[0]
    nums_part=cell[1]

    if alphs_part in static_variables.col_ref and nums_part in static_variables.row_ref:
        return True
    return False