from enum import Enum


class CellState(Enum):
    EMPTY = "."
    BLACK = "B"
    WHITE = "W"

    def is_empty(self) -> bool:
        return self == CellState.EMPTY
