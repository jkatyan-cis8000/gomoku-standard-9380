"""Runtime layer - application entry point."""

from ..config import BOARD_SIZE
from ..domain.game_state import GameState
from ..providers import create_board
from ..service import GameService
from ..types import CellState, Player, Position


def render_board(board) -> str:
    """Render the board as a string for display."""
    size = board.get_size()
    lines = []
    # Column headers
    lines.append("   " + " ".join(f"{i:2d}" for i in range(size)))
    for row in range(size):
        line = f"{row:2d}"
        for col in range(size):
            pos = Position(row, col)
            cell = board.get_cell(pos)
            if cell == CellState.EMPTY:
                line += " . "
            elif cell == CellState.BLACK:
                line += " B "
            else:
                line += " W "
        lines.append(line)
    return "\n".join(lines)


def parse_input(input_str: str) -> Position | None:
    """Parse user input in format 'row,col'."""
    try:
        parts = input_str.strip().split(",")
        if len(parts) != 2:
            return None
        row, col = int(parts[0]), int(parts[1])
        return Position(row, col)
    except (ValueError, IndexError):
        return None


def main() -> None:
    """Run the Gomoku game."""
    print("Welcome to Gomoku!")
    print("Enter moves as 'row,col' (e.g., '7,7')")
    print()

    game = GameService(BOARD_SIZE)
    board = game.get_state().board

    while not game.get_state().game_over:
        print(render_board(board))
        print(f"\nCurrent player: {game.get_state().current_player.name}")

        user_input = input("Enter your move: ")
        position = parse_input(user_input)

        if position is None:
            print("Invalid input. Please enter 'row,col'.")
            continue

        if not game.make_move(position):
            print("Invalid move. Try again.")
            continue

    print(render_board(board))
    if game.get_state().winner:
        print(f"\nPlayer {game.get_state().winner.name} wins!")
    else:
        print("\nIt's a draw!")
