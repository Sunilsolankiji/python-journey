"""Week 1 exercises. Replace each `raise NotImplementedError` with a solution."""

from collections.abc import Iterable


def clamp(value: float, low: float, high: float) -> float:
    """Return value limited to [low, high]. JS hint: Math.min(Math.max(v, lo), hi)."""
    return min(max(value, low), high)


def word_count(text: str) -> dict[str, int]:
    """Case-insensitive word frequencies, split on whitespace. Hint: collections.Counter."""
    counter = {}
    for lt in text.lower().split():
        if lt in counter:
            counter[lt] += 1
            continue
        counter[lt] = 1
    return counter



def dedupe_preserve_order[T](items: Iterable[T]) -> list[T]:
    """Remove duplicates keeping first occurrence. Hint: dict.fromkeys."""
    raise NotImplementedError


def merge_dicts(*dicts: dict[str, int]) -> dict[str, int]:
    """Merge left to right; later keys win. JS hint: {...a, ...b}."""
    raise NotImplementedError


def group_by_length(words: list[str]) -> dict[int, list[str]]:
    """Map word length -> words of that length. Hint: dict.setdefault or defaultdict."""
    raise NotImplementedError


def flatten(nested: list[list[int]]) -> list[int]:
    """Flatten one level using a comprehension. JS hint: arr.flat()."""
    raise NotImplementedError


def title_case(text: str) -> str:
    """'hello big world' -> 'Hello Big World' without str.title() quirks (split/join)."""
    raise NotImplementedError
