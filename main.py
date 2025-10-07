import argparse

from config import settings
from core.board import Board
from core.game import Game
from core.player import Player
from helpers.printer import Printer
from helpers.validator import InputValidator


def parse_args():
    parser = argparse.ArgumentParser(description='Connect 4 CLI game')
    parser.add_argument('--rows', type=int, help=f'Board rows (default {settings.base_rows})')
    parser.add_argument('--cols', type=int, help=f'Board columns (default {settings.base_columns})')
    parser.add_argument(
        '--win', type=int, help=f'Number in a row to win (default {settings.base_in_row_to_win})',
    )
    parser.add_argument(
        '--players', type=int, help=f'Number of players (default {settings.base_player_count})',
    )
    parser.add_argument('--names', nargs='+', help='Player names')
    return parser.parse_args()


def main():
    args = parse_args()

    rows = args.rows or settings.base_rows
    cols = args.cols or settings.base_columns
    win_length = args.win or settings.base_in_row_to_win
    num_players = args.players or settings.base_player_count

    board = Board(rows, cols, win_length)
    printer = Printer()
    validator = InputValidator()
    game = Game(board, printer, validator)

    base_symbols = list('XOABCDEFGHIJKLMNPQRSTUVWXYZ123456789!@#$%^&*?')
    symbols = (base_symbols * ((num_players // len(base_symbols)) + 1))[:num_players]

    players = []
    provided_names = args.names or []

    for i in range(num_players):
        if i < len(provided_names):
            name = provided_names[i]
        else:
            name = input(f'Enter name for Player {i + 1}: ') or f'Player{i + 1}'
        players.append(Player(name, symbols[i]))

    print(f'\nStarting game with {num_players} players, {rows}x{cols} board, win length = {win_length}')
    game.play(players)


if __name__ == '__main__':
    main()
