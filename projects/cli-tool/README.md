# cli-tool — `todo` command-line app

**Spec:** a small CLI that manages a JSON todo list (`~/.todo.json`, overridable with `--file`).

Commands: `add <text>`, `list [--done|--pending]`, `done <id>`, `remove <id>`.
Exit code 1 and a message on stderr for unknown ids.

Requirements: `argparse` (or `typer` later), `pathlib`, type hints, a `Todo` dataclass,
pure logic separated from I/O, tests with `tmp_path`.

Stretch: due dates, colored output, packaging as an installable script via `[project.scripts]`.

Run: `uv run python projects/cli-tool/todo.py --help`; test: `uv run pytest projects/cli-tool`.
(Tests are stubs that fail until you implement `todo.py`.)
