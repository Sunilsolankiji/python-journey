# Week 4 — asyncio & pytest

**Topics:** `async`/`await`, `asyncio.gather`, tasks, timeouts, semaphores, `async with`,
pytest fixtures, `parametrize`, `monkeypatch`, `pytest-asyncio`, mocking.

**Run:** `uv run pytest weeks/week04`

| JS | Python |
| --- | --- |
| `Promise.all` | `asyncio.gather` |
| `Promise.race` | `asyncio.wait(..., return_when=FIRST_COMPLETED)` |
| `setTimeout` promise | `await asyncio.sleep(s)` |
| top-level `await` | `asyncio.run(main())` |
| `jest.fn()` | `unittest.mock.Mock` / `AsyncMock` |
| `describe.each` | `@pytest.mark.parametrize` |

Gotcha: forgetting `await` gives a coroutine object, not a result. Blocking calls
(`time.sleep`, `requests`) freeze the event loop.

Exercises: 1 `fetch_all`, 2 `first_completed`, 3 `with_timeout`, 4 `bounded_gather`,
5 `AsyncCounter`, 6 `is_palindrome` (write your own parametrized tests).
