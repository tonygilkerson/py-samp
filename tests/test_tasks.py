"""Tests for the tasks app."""

from __future__ import annotations

from pathlib import Path

from tasks.cli import add_task, load_tasks, mark_done, save_tasks, sorted_tasks


def test_save_and_load_tasks(tmp_path: Path) -> None:
    data_file = tmp_path / "task-data.json"
    save_tasks([{"title": "buy milk", "status": "pending"}], data_file)
    assert load_tasks(data_file) == [{"title": "buy milk", "status": "pending"}]


def test_load_tasks_missing_file_returns_empty_list(tmp_path: Path) -> None:
    assert load_tasks(tmp_path / "task-data.json") == []


def test_add_task_appends_to_existing_list(tmp_path: Path) -> None:
    data_file = tmp_path / "task-data.json"
    add_task("first task", data_file)
    add_task("second task", data_file)
    assert load_tasks(data_file) == [
        {"title": "first task", "status": "pending"},
        {"title": "second task", "status": "pending"},
    ]


def test_sorted_tasks_puts_pending_first_and_done_second(tmp_path: Path) -> None:
    tasks = [
        {"title": "zebra", "status": "done"},
        {"title": "apple", "status": "pending"},
        {"title": "banana", "status": "done"},
        {"title": "cherry", "status": "pending"},
    ]
    ordered = sorted_tasks(tasks)
    assert [t["title"] for t in ordered] == ["apple", "cherry", "banana", "zebra"]


def test_mark_done_sets_status_to_done(tmp_path: Path) -> None:
    data_file = tmp_path / "task-data.json"
    add_task("buy milk", data_file)
    add_task("walk dog", data_file)
    mark_done(2, data_file)
    tasks = load_tasks(data_file)
    assert tasks[1] == {"title": "walk dog", "status": "done"}


def test_list_command_prints_summary_footer(tmp_path: Path, capsys) -> None:
    data_file = tmp_path / "task-data.json"
    save_tasks(
        [
            {"title": "buy milk", "status": "pending"},
            {"title": "walk dog", "status": "done"},
        ],
        data_file,
    )
    from tasks.cli import main

    main(["list"], path=data_file)
    out = capsys.readouterr().out
    assert "[ ] buy milk" in out
    assert "[x] walk dog" in out
    assert "1 pending, 1 done" in out
