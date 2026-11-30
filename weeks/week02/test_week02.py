from pathlib import Path

import pytest
from week02_exercises import Color, Money, Point, Stack, parse_color, read_json_file, safe_int


def test_point_distance() -> None:
    assert Point(0, 0).distance_to(Point(3, 4)) == 5.0


def test_stack() -> None:
    s: Stack[int] = Stack()
    s.push(1)
    s.push(2)
    assert s.peek() == 2
    assert s.pop() == 2
    assert len(s) == 1
    s.pop()
    with pytest.raises(IndexError):
        s.pop()


def test_money() -> None:
    assert str(Money(10, "USD") + Money(2.5, "USD")) == "12.50 USD"
    with pytest.raises(ValueError):
        Money(1, "USD") + Money(1, "EUR")


def test_safe_int() -> None:
    assert safe_int("42") == 42
    assert safe_int("x", default=7) == 7


def test_read_json_file(tmp_path: Path) -> None:
    f = tmp_path / "a.json"
    f.write_text('{"a": 1}')
    assert read_json_file(f) == {"a": 1}
    f.write_text("[1]")
    with pytest.raises(ValueError):
        read_json_file(f)


def test_parse_color() -> None:
    assert parse_color("RED") is Color.RED
    with pytest.raises(ValueError):
        parse_color("blue")
