from week01_exercises import (
    clamp,
    dedupe_preserve_order,
    flatten,
    group_by_length,
    merge_dicts,
    title_case,
    word_count,
)


def test_clamp() -> None:
    assert clamp(5, 0, 3) == 3
    assert clamp(-1, 0, 3) == 0
    assert clamp(2, 0, 3) == 2


def test_word_count() -> None:
    assert word_count("a B b  a a") == {"a": 3, "b": 2}


def test_dedupe_preserve_order() -> None:
    assert dedupe_preserve_order([3, 1, 3, 2, 1]) == [3, 1, 2]


def test_merge_dicts() -> None:
    assert merge_dicts({"a": 1, "b": 2}, {"b": 3}, {"c": 4}) == {"a": 1, "b": 3, "c": 4}


def test_group_by_length() -> None:
    assert group_by_length(["a", "bb", "c", "dd"]) == {1: ["a", "c"], 2: ["bb", "dd"]}


def test_flatten() -> None:
    assert flatten([[1], [], [2, 3]]) == [1, 2, 3]


def test_title_case() -> None:
    assert title_case("hello  big world") == "Hello Big World"
