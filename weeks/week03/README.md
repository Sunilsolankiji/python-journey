# Week 3 — Iterators, decorators, context managers

**Topics:** iterators & generators (`yield`), `itertools`, closures, decorators
(`functools.wraps`, with arguments), context managers (`with`, `contextlib`).

**Run:** `uv run pytest weeks/week03`

| JS | Python |
| --- | --- |
| `function*` / `yield` | `def` + `yield` |
| higher-order fn wrapper | `@decorator` |
| `try/finally` cleanup | `with` + `__enter__/__exit__` or `@contextmanager` |
| closure counter | `nonlocal` |

Exercises: 1 `fibonacci`, 2 `chunked`, 3 `read_lines_lazy`, 4 `timed` decorator,
5 `retry` decorator, 6 `cd` context manager, 7 `Timer` context manager class.
