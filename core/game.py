from core.board import Board
from core.player import Player
from helpers.printer import Printer
from helpers.validator import InputValidator


class Game:
    def __init__(self, board: Board, printer: Printer, validator: InputValidator):
        self.board = board
        self.printer = printer
        self.validator = validator

    def play(self, players: list[Player]):
        current_idx = 0
        self.printer.clear_screen()
        self.printer.print_board(self.board)

        while True:
            current = players[current_idx]
            move = self.validator.ask_move(current, self.board)
            self.board.drop_piece(move, current.symbol)

            self.printer.clear_screen()
            self.printer.print_board(self.board)

            if self.board.check_winner(current.symbol):
                self.printer.announce_winner(current)
                break
            if self.board.is_full():
                self.printer.announce_draw()
                break

            current_idx = (current_idx + 1) % len(players)
