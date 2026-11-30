# Python → FastAPI Backend: 16-Week Workspace

For a frontend dev (5 yrs JS) targeting a backend/FastAPI role. ~10 hrs/week: theory 30%, code 70%.

## Setup

```powershell
uv sync                 # create .venv and install deps
uv run pytest weeks/week01   # exercises fail until you solve them
uv run pytest projects       # starter project tests pass
uv run ruff check . ; uv run ruff format .
uv run mypy .
```

Layout: `weeks/weekNN` (README + exercises + tests), `projects/` (cli-tool, fastapi-starter),
`interview/python-questions.md`, `.github/workflows/ci.yml`.
Rule: every function has type hints (mypy strict).

## Plan

| Weeks | Focus |
| --- | --- |
| 1–2 | Python refresh: syntax, collections, comprehensions, classes, dataclasses, errors, files |
| 3–4 | Generators, decorators, context managers, asyncio, pytest |
| 5–6 | FastAPI + Pydantic: routing, validation, dependencies, errors |
| 7–8 | PostgreSQL, SQLAlchemy, Alembic migrations, JWT auth |
| 9–10 | Redis, background jobs (Celery/ARQ), Docker, GitHub Actions |
| 11–13 | Full-stack capstone (your JS frontend + FastAPI/Postgres backend, deployed) |
| 14–15 | Django basics (models, ORM, admin, DRF intro) + data structures & algorithms |
| 16 | CV, portfolio polish, mock interviews |

## Progress checklist

- [ ] W1 Python refresh I (`weeks/week01`)
- [ ] W2 Python refresh II (`weeks/week02`)
- [ ] W3 Generators, decorators, context managers (`weeks/week03`)
- [ ] W4 asyncio + pytest (`weeks/week04`)
- [ ] CLI tool project (`projects/cli-tool`)
- [ ] W5 FastAPI basics, Pydantic models
- [ ] W6 FastAPI dependencies, error handling, tests
- [ ] W7 PostgreSQL + SQLAlchemy
- [ ] W8 Alembic + JWT auth
- [ ] W9 Redis caching + background jobs
- [ ] W10 Docker + GitHub Actions CI/CD
- [ ] W11 Capstone: design + backend
- [ ] W12 Capstone: frontend integration + auth
- [ ] W13 Capstone: deploy, docs, tests
- [ ] W14 Django basics
- [ ] W15 DSA (arrays, hashing, trees, graphs, sorting; ~2 problems/day)
- [ ] W16 CV, portfolio, mock interviews (`interview/python-questions.md`)
