from colorama import Fore,Back,Style
from Board.build import build_board
from Game_Runner.runner import runner


class chess:
    def __init__(self):
        board=build_board(self)
        print("----------------WELCOME TO CHESS ENJOY ------------")
        winner=runner(board)
        print(f" {winner} player WON")

chess()

        
