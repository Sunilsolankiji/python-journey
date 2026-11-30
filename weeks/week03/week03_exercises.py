"""Week 3 exercises."""

from collections.abc import Callable, Iterable, Iterator
from contextlib import AbstractContextManager
from pathlib import Path
from types import TracebackType


def fibonacci() -> Iterator[int]:
    """Infinite generator: 0, 1, 1, 2, 3, ..."""
    raise NotImplementedError


def chunked[T](items: Iterable[T], size: int) -> Iterator[list[T]]:
    """Yield lists of `size` items (last may be shorter). Hint: itertools.islice."""
    raise NotImplementedError


def read_lines_lazy(path: Path) -> Iterator[str]:
    """Yield stripped lines one at a time without loading the whole file."""
    raise NotImplementedError


def timed[**P, R](func: Callable[P, R]) -> Callable[P, tuple[R, float]]:
    """Decorator: return (result, elapsed_seconds). Use functools.wraps."""
    raise NotImplementedError


def retry(times: int) -> Callable[[Callable[[], int]], Callable[[], int]]:
    """Decorator factory: call the function up to `times` times, re-raising the last error."""
    raise NotImplementedError


def cd(path: Path) -> AbstractContextManager[None]:
    """Context manager: chdir into path, always restore previous cwd. Hint: @contextmanager."""
    raise NotImplementedError


class Timer:
    """Context manager class: sets `.elapsed` (seconds) on exit; never swallows exceptions."""

    elapsed: float = 0.0

    def __enter__(self) -> "Timer":
        raise NotImplementedError

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        tb: TracebackType | None,
    ) -> None:
        raise NotImplementedError
