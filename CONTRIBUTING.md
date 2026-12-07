# Contributing Guidelines

Thank you for contributing to our project! To keep our codebase clean and maintainable, please follow these guidelines.

---

## 🛠️ General Rules

- **Branching**: Create feature branches off `main` (e.g., `feature/add-login` or `fix/cli-bug`).
- **Commits**: Write clear, descriptive commit messages.
- **Pull Requests**: Keep PRs focused on a single feature or bug fix. Ensure all tests pass before requesting a review.

---

## 🐍 Python Guidelines

- **Style**: Follow [PEP 8](https://peps.python.org/pep-0008/) conventions.
- **Formatting**: Use [Black](https://github.com/psf/black) for automatic code formatting.
- **Type Hints**: Add type annotations for function signatures where applicable.

## Environment & Commands

Use `uv` for dependency management and running all commands (do not activate `.venv` manually):

- **Setup / sync environment:** `uv sync` (creates `.venv` and installs dependencies if missing)
- **Run app:** `uv run tasks` (or `uv run python -m tasks.cli`)
- **Run tests:** `uv run pytest`
- **Run a single test:** `uv run pytest tests/test_tasks.py -k "test_name"`
- **Lint & format:** `uv run ruff check .` and `uv run ruff format --check .`

---

## 🧪 Quick Checklist Before Submitting

3. [ ] All tests pass locally.
4. [ ] Relevant documentation updated.
