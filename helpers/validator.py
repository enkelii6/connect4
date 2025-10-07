from core.board import Board
from core.player import Player


class InputValidator:
    def ask_move(self, player: Player, board: Board) -> int | None:
        valid_cols = board.get_valid_columns()

        while True:
            try:
                move = int(input(f'{player.name} ({player.symbol}), choose column {valid_cols}: '))
                if move in valid_cols:
                    return move
                print('Invalid move, try again.')

            except ValueError:
                print('Enter a number, please.')
