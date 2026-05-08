"""Game service - orchestrates game logic."""

from ..config import WINNING_LINE
from ..domain.board import Board
from ..domain.game_state import GameState
from ..types import CellState, Player, Position


class GameService:
    """Orchestrates the Gomoku game logic."""

    def __init__(self, board_size: int = 15):
        self.board = Board(board_size)
        self.state = GameState(
            board=self.board,
            current_player=Player.BLACK,
            game_over=False,
            winner=None,
        )

    def make_move(self, position: Position) -> bool:
        """Attempt to make a move at the given position."""
        if self.state.game_over:
            return False

        if not self.board.is_valid_position(position):
            return False

        if not self.board.is_empty(position):
            return False

        cell_state = (
            CellState.BLACK if self.state.current_player == Player.BLACK else CellState.WHITE
        )
        self.board.place_stone(position, cell_state)
        self.state.moves.append(position)

        if self.board.check_winner(position, cell_state):
            self.state.winner = self.state.current_player
            self.state.game_over = True
        elif self.state.board.is_full():
            self.state.game_over = True

        self._switch_player()
        return True

    def _switch_player(self) -> None:
        """Switch to the next player."""
        self.state.current_player = (
            Player.WHITE if self.state.current_player == Player.BLACK else Player.BLACK
        )

    def get_state(self) -> GameState:
        """Get the current game state."""
        return self.state

    def reset(self) -> None:
        """Reset the game to initial state."""
        board_size = self.board.get_size()
        self.board = Board(board_size)
        self.state = GameState(
            board=self.board,
            current_player=Player.BLACK,
            game_over=False,
            winner=None,
        )
