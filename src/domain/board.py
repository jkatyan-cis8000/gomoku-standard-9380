"""Board domain model."""

from ..types import CellState, Position


class Board:
    """Represents the game board."""

    def __init__(self, size: int = 15):
        self._size = size
        self._grid: list[list[CellState]] = [
            [CellState.EMPTY for _ in range(size)] for _ in range(size)
        ]

    def place_stone(self, position: Position, cell_state: CellState) -> None:
        """Place a stone on the board."""
        self._grid[position.row][position.col] = cell_state

    def get_cell(self, position: Position) -> CellState:
        """Get the cell state at a position."""
        return self._grid[position.row][position.col]

    def is_valid_position(self, position: Position) -> bool:
        """Check if a position is within bounds."""
        return 0 <= position.row < self._size and 0 <= position.col < self._size

    def is_empty(self, position: Position) -> bool:
        """Check if a position is empty."""
        return self.get_cell(position) == CellState.EMPTY

    def check_winner(self, position: Position, cell_state: CellState) -> bool:
        """Check if the move at position creates a winning line."""
        directions = [
            (0, 1),   # horizontal
            (1, 0),   # vertical
            (1, 1),   # diagonal \
            (1, -1),  # diagonal /
        ]

        for dr, dc in directions:
            count = 1
            count += self._count_in_direction(position, dr, dc, cell_state)
            count += self._count_in_direction(position, -dr, -dc, cell_state)
            if count >= 5:
                return True
        return False

    def _count_in_direction(
        self, position: Position, dr: int, dc: int, cell_state: CellState
    ) -> int:
        """Count consecutive stones in one direction."""
        count = 0
        r, c = position.row + dr, position.col + dc
        while 0 <= r < self._size and 0 <= c < self._size:
            if self._grid[r][c] == cell_state:
                count += 1
            else:
                break
            r += dr
            c += dc
        return count

    def is_full(self) -> bool:
        """Check if the board is completely filled."""
        for row in self._grid:
            if CellState.EMPTY in row:
                return False
        return True

    def get_size(self) -> int:
        """Return the board size."""
        return self._size
