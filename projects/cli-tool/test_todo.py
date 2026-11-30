from pathlib import Path

from todo import Todo, add, load, save


def test_add_assigns_incrementing_ids() -> None:
    todos: list[Todo] = []
    assert add(todos, "a").id == 1
    assert add(todos, "b").id == 2


def test_save_and_load_roundtrip(tmp_path: Path) -> None:
    f = tmp_path / "t.json"
    todos: list[Todo] = []
    add(todos, "a")
    save(f, todos)
    assert load(f) == todos
