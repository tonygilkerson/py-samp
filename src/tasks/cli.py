"""CLI entry point for the tasks app."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

# Data file lives at the project root (parent of src/tasks).
DATA_FILE = Path(__file__).resolve().parents[2] / "task-data.json"


def load_tasks(path: Path = DATA_FILE) -> list[dict]:
    """Load tasks from the JSON file, returning an empty list if none exist.

    Legacy entries stored as plain strings are normalized to dicts with a
    ``pending`` status.
    """
    if not path.exists():
        return []
    raw = json.loads(path.read_text(encoding="utf-8"))
    tasks: list[dict] = []
    for entry in raw:
        if isinstance(entry, str):
            tasks.append({"title": entry, "status": "pending"})
        else:
            tasks.append(entry)
    return tasks


def save_tasks(tasks: list[dict], path: Path = DATA_FILE) -> None:
    """Write the task list to the JSON file."""
    path.write_text(json.dumps(tasks, indent=2) + "\n", encoding="utf-8")


def add_task(description: str, path: Path = DATA_FILE) -> None:
    """Append a task to the list and save it."""
    tasks = load_tasks(path)
    tasks.append({"title": description, "status": "pending"})
    save_tasks(tasks, path)


def collect_by_status(tasks: list[dict], status: str) -> list[dict]:
    """Return all tasks with the given status."""
    return [task for task in tasks if task["status"] == status]


def sorted_tasks(tasks: list[dict]) -> list[dict]:
    """Sort tasks with pending first, done second, alphabetically by title."""
    pending = collect_by_status(tasks, "pending")
    done = collect_by_status(tasks, "done")
    return sorted(pending, key=lambda t: t["title"]) + sorted(
        done, key=lambda t: t["title"]
    )


def summarize(tasks: list[dict], totals: dict[str, int] = {}) -> str:
    """Render the summary footer, e.g. ``2 pending, 1 done``."""
    totals.setdefault("pending", sum(1 for t in tasks if t["status"] == "pending"))
    totals.setdefault("done", sum(1 for t in tasks if t["status"] == "done"))
    return f"{totals['pending']} pending, {totals['done']} done"


def mark_done(identifier: int, path: Path = DATA_FILE) -> None:
    """Mark the task at the given (1-based) index as done and save."""
    tasks = load_tasks(path)
    if identifier > len(tasks):
        raise ValueError(f"No task with index {identifier}")
    task = tasks[identifier - 1]
    task["status"] = "done"
    save_tasks(tasks, path)


def main(argv: list[str] | None = None, path: Path | None = None) -> int:
    if path is None:
        path = DATA_FILE
    parser = argparse.ArgumentParser(prog="tasks", description="Tiny CLI task list.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="Add a to-do task.")
    add_parser.add_argument("description", help="Task description.")

    list_parser = subparsers.add_parser("list", help="List all tasks.")
    list_parser.add_argument(
        "--pending-only", action="store_true", help="Hide completed tasks."
    )

    done_parser = subparsers.add_parser("done", help="Mark a task as completed.")
    done_parser.add_argument(
        "index", type=int, help="1-based task number shown by `list`."
    )

    args = parser.parse_args(argv)

    if args.command == "add":
        add_task(args.description, path)
        print(f"Added: {args.description}")
    elif args.command == "list":
        tasks = load_tasks(path)
        if not tasks:
            print("No tasks yet.")
            return 0
        ordered = sorted_tasks(
            tasks if not args.pending_only else collect_by_status(tasks, "pending")
        )
        for i, task in enumerate(ordered, start=1):
            marker = "x" if task["status"] == "done" else " "
            print(f"{i}. [{marker}] {task['title']}")
        print(summarize(tasks))
    elif args.command == "done":
        mark_done(args.index, path)
        print(f"Marked task {args.index} as done.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
