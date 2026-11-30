"""Week 4 exercises."""

from collections.abc import Awaitable, Callable, Sequence


async def fetch_all(fetchers: Sequence[Callable[[], Awaitable[int]]]) -> list[int]:
    """Run all fetchers concurrently, results in input order. JS hint: Promise.all."""
    raise NotImplementedError


async def first_completed(fetchers: Sequence[Callable[[], Awaitable[str]]]) -> str:
    """Return the first result to finish and cancel the rest. JS hint: Promise.race."""
    raise NotImplementedError


async def with_timeout(fetcher: Callable[[], Awaitable[str]], seconds: float) -> str | None:
    """Return the result or None if it takes longer than `seconds`."""
    raise NotImplementedError


async def bounded_gather(
    fetchers: Sequence[Callable[[], Awaitable[int]]], limit: int
) -> tuple[list[int], int]:
    """Run with at most `limit` concurrent; return (results in order, max concurrency seen)."""
    raise NotImplementedError


class AsyncCounter:
    """Async context manager tracking active users: `active` +1 on enter, -1 on exit."""

    active: int = 0

    async def __aenter__(self) -> "AsyncCounter":
        raise NotImplementedError

    async def __aexit__(self, *exc_info: object) -> None:
        raise NotImplementedError


def is_palindrome(text: str) -> bool:
    """Ignore case and non-alphanumerics. Test this one with @pytest.mark.parametrize."""
    raise NotImplementedError
