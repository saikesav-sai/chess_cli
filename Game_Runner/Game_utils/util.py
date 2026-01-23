from Game_Runner.Error_handler import error_catcher


col_ref=['a','b','c','d','e','f','g','h']
row_ref=['1','2','3','4','5','6','7','8']
piece_ref={
            'pawn'   : 'P',
            'rook'   : 'R',
            'bishop' : 'B',
            'knight' : 'K',
            'king'   : 'KI',
            'queen'  : 'Q'
        }

def print_board(board):
    cells=put_pieces_on_board(board.yellow,board.green)
    print("   "+"   ".join(board.col_ref))
    print()
    for i in range(8):
        print(board.row_ref[i]+"  "+"   ".join(cells[i]))
        print()


def put_pieces_on_board(yellow,green):
    cells=[['-' for _ in range(8)]for _ in range(8)]
    # putting white pieces
    for piece,cords in yellow.items():
        for text in cords:
            row,col=cell_to_index(text)
            cells[row][col]=f"\033[93m{piece_ref[piece]}\033[00m"

    # putting black pieces
    for piece,cords in green.items():
        for text in cords:
            row,col=cell_to_index(text)
            cells[row][col]=f"\033[92m{piece_ref[piece]}\033[00m"

    return cells

def cell_to_index(text:str):
    text=list(text)
    col=text[0]
    row=text[1]
    return int(row_ref.index(row)),int(col_ref.index(col))

def index_to_cell(row,col):
    return col_ref[col]+str(row)


def get_winner(board):
    return change_current_player(board)

def update_current_player(board):
    board.current_player=change_current_player(board)

def change_current_player(board):
    if board.current_player == 'yellow':
        return 'green'
    else:
        return 'yellow'
    
def take_user_input():
    
    print("Enter Move",end=" ")
    text=input()
    
    # if input q then exit the program
    if text=='q':
        exit(0)

    soruce,distination=text.split(" ")
    return soruce,distination

def update_piece_position(board,source_cell,distination_cell):
    player=board.current_player
    player_data=getattr(board,player)

    piece_type,positon=get_piece_type(player_data,source_cell)
    player_data[piece_type][int(positon)]=distination_cell


def is_legal_input(board,source_cell,distination_cell):
    player=board.current_player
    player_data=getattr(board,player)
    if is_player_contains_source_cell(player_data,source_cell):
        return True
    else:
        return False

def clrscr():
    import os
    os.system('cls' if os.name == 'nt' else 'clear')


def get_piece_type(player_data,cell):
    for key,values in  player_data.items():
        if cell in values:
            return key, values.index(cell)
            
def is_player_contains_source_cell(player_data,cell):
    for key,values in  player_data.items():
        if cell in values:
            return True
    return False
