from core.board import Board
from core.game import Game
from core.player import Player
from helpers.printer import Printer
from helpers.validator import InputValidator


def test_game_init():
    b = Board(6, 7, 4)
    p = Printer()
    v = InputValidator()
    g = Game(b, p, v)
    assert isinstance(g.board, Board)
    assert isinstance(g.printer, Printer)
    assert isinstance(g.validator, InputValidator)


def test_game_play_sequence(monkeypatch):
    b = Board(6, 7, 4)
    g = Game(b, Printer(), InputValidator())
    players = [Player('A', 'X'), Player('B', 'O')]

    inputs = iter(['0', '0', '1', '1', '2', '2', '3'])
    monkeypatch.setattr('builtins.input', lambda _: next(inputs))

    g.play(players)

    assert b.check_winner('X')
