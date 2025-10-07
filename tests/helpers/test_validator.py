import pytest

from core.board import Board
from core.player import Player
from helpers.validator import InputValidator


@pytest.fixture
def board():
    return Board(rows=6, cols=7, win_length=4)


@pytest.fixture
def player():
    return Player('Alice', 'X')


def test_ask_move_valid(monkeypatch, board, player):
    validator = InputValidator()
    monkeypatch.setattr('builtins.input', lambda _: '3')
    move = validator.ask_move(player, board)
    assert move == 3


def test_ask_move_invalid_then_valid(monkeypatch, board, player):
    validator = InputValidator()
    inputs = iter(['abc', '99', '2'])
    monkeypatch.setattr('builtins.input', lambda _: next(inputs))
    move = validator.ask_move(player, board)
    assert move == 2


def test_ask_move_full_column(monkeypatch, board, player):
    validator = InputValidator()

    for _ in range(board.rows):
        board.drop_piece(0, player.symbol)

    inputs = iter(['0', '1'])
    monkeypatch.setattr('builtins.input', lambda _: next(inputs))

    move = validator.ask_move(player, board)
    assert move == 1
