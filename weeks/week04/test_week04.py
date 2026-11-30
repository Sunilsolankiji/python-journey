import asyncio
from collections.abc import Awaitable, Callable

import pytest
from week04_exercises import (
    AsyncCounter,
    bounded_gather,
    fetch_all,
    first_completed,
    is_palindrome,
    with_timeout,
)


def delayed[T](value: T, delay: float) -> Callable[[], Awaitable[T]]:
    async def run() -> T:
        await asyncio.sleep(delay)
        return value

    return run


async def test_fetch_all() -> None:
    assert await fetch_all([delayed(1, 0.02), delayed(2, 0.01)]) == [1, 2]


async def test_first_completed() -> None:
    assert await first_completed([delayed("slow", 0.2), delayed("fast", 0.01)]) == "fast"


async def test_with_timeout() -> None:
    assert await with_timeout(delayed("ok", 0.01), 1) == "ok"
    assert await with_timeout(delayed("late", 0.5), 0.05) is None


async def test_bounded_gather() -> None:
    results, peak = await bounded_gather([delayed(i, 0.01) for i in range(6)], limit=2)
    assert results == list(range(6))
    assert peak == 2


async def test_async_counter() -> None:
    c = AsyncCounter()
    async with c:
        assert c.active == 1
    assert c.active == 0


@pytest.mark.parametrize(
    ("text", "expected"),
    [("Racecar", True), ("A man, a plan, a canal: Panama", True), ("hello", False)],
)
def test_is_palindrome(text: str, expected: bool) -> None:
    assert is_palindrome(text) is expected
