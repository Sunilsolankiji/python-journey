# Python interview questions

Answer each aloud in ~60 seconds; add notes as you learn.

**GIL** — Global Interpreter Lock: only one thread runs Python bytecode at a time in CPython.
Threads don't speed up CPU-bound work (use `multiprocessing`/native libs); they're fine for I/O.
Free-threaded builds (3.13+) are experimental.

**Mutability** — list/dict/set mutable; int/str/tuple/frozenset immutable. Gotcha: mutable default
args (`def f(x=[])`) are shared across calls; use `None` and create inside. Assignment copies
references, not objects (`copy`/`deepcopy`).

**`is` vs `==`** — identity vs equality. Use `is None`.

**Decorators** — functions taking a function and returning a function; use `functools.wraps`;
with arguments needs a factory (three nested levels).

**Generators** — `yield` makes lazy iterators with suspended state; memory-efficient pipelines.

**Context managers** — `with` guarantees cleanup via `__enter__/__exit__` or `@contextmanager`.

**Async** — `asyncio` is single-threaded cooperative concurrency; `await` yields to the event loop.
Never block the loop; use `run_in_executor`/threads for blocking calls. `gather` vs `TaskGroup`.

**Threads vs processes vs asyncio** — I/O-bound many connections: asyncio; blocking libs: threads;
CPU-bound: processes.

**`*args` / `**kwargs`**, **`__slots__`**, **MRO** (C3 linearization, `super()`),
**dunder methods**, **`@classmethod` vs `@staticmethod`**, **list vs generator comprehension**.

**Memory** — reference counting plus cyclic GC; `weakref`.

**FastAPI** — dependency injection (`Depends`), Pydantic validation, `async def` vs `def` endpoints
(sync ones run in a threadpool), lifespan events, background tasks, middleware.

**SQLAlchemy/DB** — session lifecycle, N+1 queries, migrations (Alembic), transactions, indexes.

**Testing** — fixtures, parametrize, mocking at the boundary, `TestClient`/dependency overrides.
