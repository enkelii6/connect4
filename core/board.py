class Board:
    def __init__(self, rows: int, cols: int, win_length: int):
        self.rows = rows
        self.cols = cols
        self.win_length = win_length
        self.grid = [[' ' for _ in range(cols)] for _ in range(rows)]

    def drop_piece(self, col: int, piece: str) -> bool:
        for row in reversed(range(self.rows)):
            if self.grid[row][col] == ' ':
                self.grid[row][col] = piece
                return True

        return False

    def is_valid_move(self, col: int) -> bool:
        return 0 <= col < self.cols and self.grid[0][col] == ' '

    def get_valid_columns(self) -> list[int]:
        return [c for c in range(self.cols) if self.is_valid_move(c)]

    def is_full(self) -> bool:
        return all(self.grid[0][c] != ' ' for c in range(self.cols))

    def check_winner(self, piece: str) -> bool:
        return any(
            [
                self._check_horizontal(piece),
                self._check_vertical(piece),
                self._check_diagonal_down(piece),
                self._check_diagonal_up(piece),
            ],
        )

    def _check_horizontal(self, piece: str) -> bool:
        w = self.win_length
        for r in range(self.rows):
            for c in range(self.cols - w + 1):
                if all(self.grid[r][c + i] == piece for i in range(w)):
                    return True

        return False

    def _check_vertical(self, piece: str) -> bool:
        w = self.win_length
        for c in range(self.cols):
            for r in range(self.rows - w + 1):
                if all(self.grid[r + i][c] == piece for i in range(w)):
                    return True

        return False

    def _check_diagonal_down(self, piece: str) -> bool:
        w = self.win_length
        for r in range(self.rows - w + 1):
            for c in range(self.cols - w + 1):
                if all(self.grid[r + i][c + i] == piece for i in range(w)):
                    return True

        return False

    def _check_diagonal_up(self, piece: str) -> bool:
        w = self.win_length
        for r in range(w - 1, self.rows):
            for c in range(self.cols - w + 1):
                if all(self.grid[r - i][c + i] == piece for i in range(w)):
                    return True

        return False
