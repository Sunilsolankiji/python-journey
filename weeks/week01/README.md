# Week 1 — Python refresh I

**Topics:** types & truthiness, f-strings, lists/dicts/sets/tuples, comprehensions,
slicing, unpacking, functions (`*args`, `**kwargs`, defaults), type hints, `collections`.

**Run:** `uv run pytest weeks/week01` — edit `week01_exercises.py` until green.

| JS | Python |
| --- | --- |
| `arr.map(f).filter(g)` | `[f(x) for x in xs if g(x)]` |
| `{...a, ...b}` | `{**a, **b}` or `a \| b` |
| `const [a, b] = arr` | `a, b = seq` (also `a, *rest = seq`) |
| `obj?.x ?? d` | `d.get("x", default)` |
| `Object.entries(o)` | `o.items()` |
| `[...new Set(a)]` | `list(dict.fromkeys(a))` (keeps order) |
| `` `hi ${x}` `` | `f"hi {x}"` |

Exercises: 1 `clamp`, 2 `word_count`, 3 `dedupe_preserve_order`, 4 `merge_dicts`,
5 `group_by_length`, 6 `flatten`, 7 `title_case`.
