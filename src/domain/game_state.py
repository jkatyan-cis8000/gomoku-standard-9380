"""Game state domain model."""

from dataclasses import dataclass, field
from typing import Optional

from ..domain.board import Board
from ..types import CellState, Player, Position


@dataclass
class GameState:
    """Represents the current state of the game."""

    board: Board
    current_player: Player
    game_over: bool = False
    winner: Optional[Player] = None
    moves: list[Position] = field(default_factory=list)

    def is_full(self) -> bool:
        """Check if the board is full."""
        for row in self.board._grid:
            if CellState.EMPTY in row:
                return False
        return True
