import os
from itertools import islice
from pathlib import Path

import pytest
from week03_exercises import Timer, cd, chunked, fibonacci, read_lines_lazy, retry, timed


def test_fibonacci() -> None:
    assert list(islice(fibonacci(), 7)) == [0, 1, 1, 2, 3, 5, 8]


def test_chunked() -> None:
    assert list(chunked(range(5), 2)) == [[0, 1], [2, 3], [4]]


def test_read_lines_lazy(tmp_path: Path) -> None:
    f = tmp_path / "x.txt"
    f.write_text("a\n b \n")
    it = read_lines_lazy(f)
    assert next(it) == "a"
    assert list(it) == ["b"]


def test_timed() -> None:
    @timed
    def add(a: int, b: int) -> int:
        return a + b

    result, elapsed = add(1, 2)
    assert result == 3
    assert elapsed >= 0
    assert add.__name__ == "add"


def test_retry() -> None:
    calls = {"n": 0}

    @retry(3)
    def flaky() -> int:
        calls["n"] += 1
        if calls["n"] < 3:
            raise RuntimeError("boom")
        return 9

    assert flaky() == 9

    @retry(2)
    def always() -> int:
        raise ValueError("nope")

    with pytest.raises(ValueError):
        always()


def test_cd(tmp_path: Path) -> None:
    before = Path.cwd()
    with cd(tmp_path):
        assert Path.cwd() == tmp_path.resolve()
    assert Path.cwd() == before
    with pytest.raises(RuntimeError), cd(tmp_path):
        raise RuntimeError
    assert os.getcwd() == str(before)


def test_timer() -> None:
    with Timer() as t:
        pass
    assert t.elapsed >= 0
    with pytest.raises(KeyError), Timer():
        raise KeyError("x")
