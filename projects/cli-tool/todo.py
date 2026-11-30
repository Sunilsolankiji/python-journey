"""Todo CLI stub. See README.md for the spec."""

from dataclasses import dataclass
from pathlib import Path


@dataclass
class Todo:
    id: int
    text: str
    done: bool = False


def load(path: Path) -> list[Todo]:
    raise NotImplementedError


def save(path: Path, todos: list[Todo]) -> None:
    raise NotImplementedError


def add(todos: list[Todo], text: str) -> Todo:
    raise NotImplementedError


def main(argv: list[str] | None = None) -> int:
    raise NotImplementedError


if __name__ == "__main__":
    raise SystemExit(main())
