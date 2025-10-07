import os
import time

from core.board import Board
from core.player import Player


class Printer:
    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def print_board(self, board: Board):
        print('\n  ' + ' '.join(str(i) for i in range(board.cols)))
        for row in board.grid:
            print('| ' + ' '.join(row) + ' |')
        print('-' * (board.cols * 2 + 3))

    def announce_winner(self, player: Player):
        print(f'\n{player.name} ({player.symbol}) wins!\n')

    def announce_draw(self):
        print("\nIt's a draw!\n")
        time.sleep(1)
