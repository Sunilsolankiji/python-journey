"""Week 2 exercises."""

from dataclasses import dataclass
from enum import Enum
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class Point:
    """Immutable 2D point. Implement `distance_to(other) -> float` (Euclidean)."""

    x: float
    y: float

    def distance_to(self, other: "Point") -> float:
        raise NotImplementedError


class Stack[T]:
    """LIFO stack: push, pop (IndexError when empty), peek, __len__. JS hint: array push/pop."""

    def push(self, item: T) -> None:
        raise NotImplementedError

    def pop(self) -> T:
        raise NotImplementedError

    def peek(self) -> T:
        raise NotImplementedError

    def __len__(self) -> int:
        raise NotImplementedError


@dataclass(frozen=True)
class Money:
    """Implement __add__ (same currency, else ValueError) and __str__ -> '12.50 USD'."""

    amount: float
    currency: str

    def __add__(self, other: "Money") -> "Money":
        raise NotImplementedError

    def __str__(self) -> str:
        raise NotImplementedError


def safe_int(value: str, default: int = 0) -> int:
    """Parse int or return default on ValueError. JS hint: parseInt + NaN check."""
    raise NotImplementedError


def read_json_file(path: Path) -> dict[str, Any]:
    """Load JSON object from file; raise ValueError if the top level is not an object."""
    raise NotImplementedError


class Color(Enum):
    RED = "red"
    GREEN = "green"


def parse_color(name: str) -> Color:
    """Case-insensitive lookup; raise ValueError for unknown names."""
    raise NotImplementedError
