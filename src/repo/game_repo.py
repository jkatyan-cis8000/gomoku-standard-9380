"""Repo layer - data persistence interface."""

from abc import ABC, abstractmethod
from typing import Optional

from ..domain.game_state import GameState


class GameRepo(ABC):
    """Interface for game state persistence."""

    @abstractmethod
    def save(self, state: GameState, game_id: str) -> None:
        """Save a game state."""
        pass

    @abstractmethod
    def load(self, game_id: str) -> Optional[GameState]:
        """Load a game state by ID."""
        pass

    @abstractmethod
    def delete(self, game_id: str) -> bool:
        """Delete a game state by ID."""
        pass
