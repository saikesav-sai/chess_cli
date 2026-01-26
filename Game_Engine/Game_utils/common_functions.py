from Game_Engine.static_variables import col_ref,row_ref
def cell_to_index(text:str):
    text=list(text)
    col=text[0]
    row=text[1]
    return int(row_ref.index(row)),int(col_ref.index(col))

def index_to_cell(row:int,col:int):
    return col_ref[col]+str(row)

def clrscr():
    import os
    os.system('cls' if os.name == 'nt' else 'clear')

def get_piece_type_at_cell(cell:str,player:complex)-> str:
    piece_type:str=None
    for piece_type,pieces in player.items():
        for piece in pieces:
            if piece==cell:
                piece_type=piece_type
    return piece_type if piece_type else ''