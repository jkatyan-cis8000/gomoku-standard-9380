import sys
from typing import Optional

from ..types import CellState, Player
from ..service import Game
from ..config import BOARD_SIZE


def clear_screen() -> None:
    print("\033[2J\033[H", end="")


def display_board(game: Game) -> None:
    clear_screen()
    print("  " + " ".join(f"{i:2d}" for i in range(BOARD_SIZE)))
    
    for row in range(BOARD_SIZE):
        row_str = f"{row:2d}"
        for col in range(BOARD_SIZE):
            cell = game.board[row][col]
            if cell == CellState.EMPTY:
                row_str += " . "
            elif cell == CellState.BLACK:
                row_str += " B "
            elif cell == CellState.WHITE:
                row_str += " W "
        print(row_str)
    
    print()


def get_player_input() -> Optional[tuple[int, int]]:
    try:
        user_input = input("Enter row,col (or 'q' to quit): ").strip()
        if user_input.lower() == "q":
            return None
        parts = user_input.split(",")
        row, col = int(parts[0].strip()), int(parts[1].strip())
        return (row, col)
    except (ValueError, IndexError):
        print("Invalid input. Enter row,col (e.g., 7,7)")
        return get_player_input()


def display_winner(game: Game) -> None:
    if game.winner:
        print(f"Player {game.winner.value} wins!")
    else:
        print("It's a draw!")


def play_game() -> None:
    game = Game()
    
    while not game.is_over:
        display_board(game)
        print(f"Current player: {game.current_player.value}")
        
        move = get_player_input()
        if move is None:
            print("Game cancelled.")
            return
        
        row, col = move
        if not game.make_move(row, col):
            print("Invalid move. Try again.")
    
    display_board(game)
    display_winner(game)


def main() -> None:
    try:
        play_game()
    except KeyboardInterrupt:
        print("\nGame interrupted.")
        sys.exit(0)


if __name__ == "__main__":
    main()
