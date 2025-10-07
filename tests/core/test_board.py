import pytest

from core.board import Board


@pytest.mark.parametrize('rows,cols,win', [
    (4, 4, 3),
    (6, 7, 4),
    (10, 10, 5),
    (8, 9, 6),
])
def test_board_init(rows, cols, win):
    b = Board(rows, cols, win)
    assert b.rows == rows
    assert b.cols == cols
    assert b.win_length == win
    assert len(b.grid) == rows
    assert len(b.grid[0]) == cols


@pytest.fixture
def board():
    return Board(rows=6, cols=7, win_length=4)


def test_drop_piece(board):
    assert board.drop_piece(0, 'X')
    assert board.grid[-1][0] == 'X'


def test_drop_piece_column_full(board):
    for _ in range(board.rows):
        board.drop_piece(0, 'X')
    assert not board.drop_piece(0, 'O')


def test_is_full(board):
    for c in range(board.cols):
        for _ in range(board.rows):
            board.drop_piece(c, 'X')
    assert board.is_full()


@pytest.mark.parametrize('size,win,moves,piece', [
    ((4, 4), 3, [(3, 0), (3, 1), (3, 2)], 'X'),
    ((6, 7), 4, [(5, 0), (4, 0), (3, 0), (2, 0)], 'O'),
    ((10, 10), 5, [(5, 5), (6, 6), (7, 7), (8, 8), (9, 9)], 'A'),
    ((8, 9), 6, [(7, 0), (6, 1), (5, 2), (4, 3), (3, 4), (2, 5)], 'Z'),
])
def test_check_winner_various(size, win, moves, piece):
    rows, cols = size
    b = Board(rows, cols, win)
    for r, c in moves:
        b.grid[r][c] = piece
    assert b.check_winner(piece), f'Failed on {rows}x{cols} board (win={win})'


def test_no_winner(board):
    board.drop_piece(0, 'X')
    board.drop_piece(1, 'O')
    board.drop_piece(2, 'X')
    board.drop_piece(3, 'O')
    assert not board.check_winner('X')
    assert not board.check_winner('O')
