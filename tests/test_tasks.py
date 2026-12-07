"""Tests for the tasks app."""

from __future__ import annotations

from pathlib import Path

from tasks.cli import add_task, load_tasks, save_tasks


def test_save_and_load_tasks(tmp_path: Path) -> None:
    data_file = tmp_path / "task-data.json"
    save_tasks(["buy milk", "walk dog"], data_file)
    assert load_tasks(data_file) == ["buy milk", "walk dog"]


def test_load_tasks_missing_file_returns_empty_list(tmp_path: Path) -> None:
    assert load_tasks(tmp_path / "task-data.json") == []


def test_add_task_appends_to_existing_list(tmp_path: Path) -> None:
    data_file = tmp_path / "task-data.json"
    add_task("first task", data_file)
    add_task("second task", data_file)
    assert load_tasks(data_file) == ["first task", "second task"]
