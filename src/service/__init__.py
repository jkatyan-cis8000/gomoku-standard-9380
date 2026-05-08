from typing import List, Optional, Tuple

from ..types import CellState, Player, Position
from ..config import BOARD_SIZE, WINNING_LINE


class Game:
    def __init__(self):
        self.board: List[List[CellState]] = [
            [CellState.EMPTY for _ in range(BOARD_SIZE)] for _ in range(BOARD_SIZE)
        ]
        self.current_player: Player = Player.BLACK
        self.moves: List[Position] = []
        self.winner: Optional[Player] = None
        self.is_over: bool = False

    def make_move(self, row: int, col: int) -> bool:
        if self.is_over or self.board[row][col] != CellState.EMPTY:
            return False

        self.board[row][col] = CellState.BLACK if self.current_player == Player.BLACK else CellState.WHITE
        self.moves.append(Position(row, col))

        if self._check_win(row, col):
            self.winner = self.current_player
            self.is_over = True
        elif len(self.moves) == BOARD_SIZE * BOARD_SIZE:
            self.is_over = True

        self._switch_player()
        return True

    def _switch_player(self) -> None:
        self.current_player = Player.WHITE if self.current_player == Player.BLACK else Player.BLACK

    def _check_win(self, row: int, col: int) -> bool:
        cell = self.board[row][col]
        directions = [
            (0, 1),
            (1, 0),
            (1, 1),
            (1, -1),
        ]

        for dr, dc in directions:
            count = 1
            count += self._count_in_direction(row, col, dr, dc, cell)
            count += self._count_in_direction(row, col, -dr, -dc, cell)
            if count >= WINNING_LINE:
                return True
        return False

    def _count_in_direction(self, row: int, col: int, dr: int, dc: int, cell: CellState) -> int:
        count = 0
        r, c = row + dr, col + dc
        while 0 <= r < BOARD_SIZE and 0 <= c < BOARD_SIZE and self.board[r][c] == cell:
            count += 1
            r += dr
            c += dc
        return count

    def get_valid_moves(self) -> List[Position]:
        moves = []
        for r in range(BOARD_SIZE):
            for c in range(BOARD_SIZE):
                if self.board[r][c] == CellState.EMPTY:
                    moves.append(Position(r, c))
        return moves
