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