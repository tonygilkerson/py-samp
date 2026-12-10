# Code Review Policy

Reviewers must verify that changes meet the standards below. Only report issues that can be verified directly from the code diff, repository files, and tests.

## Scope and Documentation

- **Focused Changes**: Keep changes scoped to a single feature or bug fix. Flag unrelated refactors or mixed concerns.
- **Documentation**: Flag missing or outdated documentation (such as `README.md`, docstrings, or CLI usage docs) when public interfaces, CLI commands, or behavior change.

## Python Standards

- **Formatting and Style**: Flag code that violates PEP 8, Black, or `ruff format` conventions (such as non-4-space indentation, inconsistent quote styles, or non-standard naming).
- **Type Annotations**: Public functions and new or modified function signatures must include type annotations for parameters and return values.
- **Linting and Code Quality**: Flag issues caught by `ruff check`, including unused imports, unused variables, bare `except:` clauses, and mutable default arguments.
- **Tooling and Commands**: Any new scripts, CI configs, or documentation commands must use `uv` (e.g., `uv run pytest`, `uv run ruff`) rather than manual `.venv` activation or raw `pip` commands.

## Testing

- **Test Coverage**: New or modified Python logic must have corresponding unit tests written for `pytest` (in `test_*.py` or `*_test.py` files).
- **Test Quality**: Flag brittle tests, missing assertions, or tests that rely on external state without proper fixtures or mocking.

## Exclusions

- Do not flag branch naming or commit message formatting unless commit metadata is explicitly included in the review input.
- Do not fail a review solely because `uv run pytest` or `uv run ruff` execution logs are not present if the code and tests themselves are valid.