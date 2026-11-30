# Week 2 — Python refresh II

**Topics:** classes, `@dataclass`, dunder methods, inheritance vs composition, exceptions,
files & `pathlib`, `json`, modules/packages, `enum`, `typing` (`Optional`, `Protocol`, `TypedDict`).

**Run:** `uv run pytest weeks/week02`

| JS | Python |
| --- | --- |
| `class A { constructor(x){} }` | `class A: def __init__(self, x: int) -> None` |
| `this` | `self` (explicit first parameter) |
| `toString()` | `__str__` / `__repr__` |
| `try/catch/finally` | `try/except/finally` (+ `else`) |
| `JSON.parse/stringify` | `json.loads/dumps` |
| `null` / `undefined` | `None` (compare with `is None`) |
| `interface` | `Protocol` / `TypedDict` |

Exercises: 1 `Point` dataclass, 2 `Stack`, 3 `Money` with dunders, 4 `safe_int`,
5 `read_json_file`, 6 `Color` enum parsing.
