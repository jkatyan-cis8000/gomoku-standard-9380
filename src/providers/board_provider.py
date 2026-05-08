"""Providers layer - instance factories."""

from ..domain.board import Board


def create_board(size: int = 15) -> Board:
    """Create a new board instance."""
    return Board(size)
