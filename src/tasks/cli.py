"""CLI entry point for the tasks app."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

# Data file lives at the project root (parent of src/tasks).
DATA_FILE = Path(__file__).resolve().parents[2] / "task-data.json"


def load_tasks(path: Path = DATA_FILE) -> list[str]:
    """Load tasks from the JSON file, returning an empty list if none exist."""
    if not path.exists():
        return []
    return json.loads(path.read_text(encoding="utf-8"))


def save_tasks(tasks: list[str], path: Path = DATA_FILE) -> None:
    """Write the task list to the JSON file."""
    path.write_text(json.dumps(tasks, indent=2) + "\n", encoding="utf-8")


def add_task(description: str, path: Path = DATA_FILE) -> None:
    """Append a task to the list and save it."""
    tasks = load_tasks(path)
    tasks.append(description)
    save_tasks(tasks, path)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="tasks", description="Tiny CLI task list.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="Add a to-do task.")
    add_parser.add_argument("description", help="Task description.")

    subparsers.add_parser("list", help="List all tasks.")

    args = parser.parse_args(argv)

    if args.command == "add":
        add_task(args.description)
        print(f"Added: {args.description}")
    elif args.command == "list":
        tasks = load_tasks()
        if not tasks:
            print("No tasks yet.")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
