# AGENTS.md

## Project Overview

Tiny CLI task-list app used to keep track of my to-dos. Primary entry point: `src/tasks/cli.py`.

## Environment & Commands

Use `uv` for dependency management and running all commands (do not activate `.venv` manually):

- **Setup / sync environment:** `uv sync` (creates `.venv` and installs dependencies if missing)
- **Run app:** `uv run tasks` (or `uv run python -m tasks.cli`)
- **Run tests:** `uv run pytest`
- **Run a single test:** `uv run pytest tests/test_tasks.py -k "test_name"`
- **Lint & format:** `uv run ruff check .` and `uv run ruff format --check .`
- **Type check:** `uv run mypy src/`

Always run `uv run pytest` and `uv run ruff check .` before finishing a task.

## Project Structure

```text
├── pyproject.toml        # Project metadata, dependencies, and tool configs
├── src/tasks/            # Application source code
└── tests/                # Pytest test suite (mirrors src/ structure)
```
