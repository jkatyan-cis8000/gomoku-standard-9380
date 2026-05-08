# ARCHITECTURE.md

Written by team-lead before spawning teammates. This is the shared blueprint —
teammates read it to understand what they are building and how their module fits.
Update it when the structure changes; do not let it drift from the actual code.

## Module Structure

```
src/
├── types/
│   ├── __init__.py      — Type exports
│   ├── player.py        — Player (BLACK, WHITE)
│   ├── cell_state.py    — CellState (EMPTY, BLACK, WHITE)
│   └── position.py      — Position (row, col)
├── config/
│   ├── __init__.py      — Config exports
│   └── settings.py      — BOARD_SIZE=15, WINNING_LINE=5
├── domain/
│   ├── __init__.py      — Domain exports
│   ├── board.py         — Board grid, move validation, win detection
│   └── game_state.py    — Game state, turn management
├── repo/
│   ├── __init__.py      — Repo exports
│   └── game_repo.py     — Game persistence interface
├── service/
│   ├── __init__.py      — Service exports
│   └── game_service.py  — Game logic orchestration
├── providers/
│   ├── __init__.py      — Provider exports
│   └── board_provider.py — Board instance factory
├── utils/
│   ├── __init__.py      — Utility exports
│   └── validators.py    — Input validation helpers
├── ui/
│   ├── __init__.py      — UI exports
│   └── terminal.py      — Terminal rendering, user input
└── main.py              — Application entry point
```

## Interfaces

### types/
- `player.py`: Player enum (BLACK, WHITE) with `opposite()` method
- `cell_state.py`: CellState enum (EMPTY, BLACK, WHITE) with `is_empty()` method
- `position.py`: Position dataclass with `row`, `col` fields, validation

### config/
- `settings.py`: BOARD_SIZE (int, 15), WINNING_LINE (int, 5)

### domain/
- `board.py`: Board class with `place_stone(position, cell_state)`, `get_cell(position)`, `check_winner()`
- `game_state.py`: GameState dataclass with `board`, `current_player`, `game_over`, `winner`

### repo/
- `game_repo.py`: GameRepo interface with `save(game_state)`, `load()`, `delete(game_id)`

### service/
- `game_service.py`: GameService with `make_move(position)`, `get_state()`, `reset()`

### providers/
- `board_provider.py`: create_board() -> Board

### utils/
- `validators.py`: validate_position(row, col), validate_board_size(size)

### ui/
- `terminal.py`: render_board(board), parse_input(), display_message(msg)

## Shared Data Structures

```
Player = Enum('Player', ['BLACK', 'WHITE'])

CellState = Enum('CellState', ['EMPTY', 'BLACK', 'WHITE'])

@dataclass
class Position:
    row: int
    col: int

@dataclass
class GameState:
    board: Board
    current_player: Player
    game_over: bool
    winner: Player | None
```

## External Dependencies

None — pure Python standard library implementation.
