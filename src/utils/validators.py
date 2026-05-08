"""Utils layer - utility functions."""

from typing import Tuple


def validate_position(row: int, col: int, size: int) -> Tuple[bool, str]:
    """Validate that a position is within board bounds."""
    if not (0 <= row < size):
        return False, f"Row {row} is out of bounds (0-{size-1})"
    if not (0 <= col < size):
        return False, f"Col {col} is out of bounds (0-{size-1})"
    return True, "Position is valid"


def validate_board_size(size: int) -> Tuple[bool, str]:
    """Validate board size is reasonable."""
    if size < 5:
        return False, f"Board size {size} is too small (minimum 5)"
    if size > 30:
        return False, f"Board size {size} is too large (maximum 30)"
    return True, f"Board size {size} is valid"
