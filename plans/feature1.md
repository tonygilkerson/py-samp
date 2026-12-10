Python CLI task app:

### Feature Requirements

1. **Mark tasks as done:** Add a CLI command/option (e.g., `done <id_or_index>`) that marks a task as completed in the JSON storage file.
2. **Sorted list output:** Update the `list` command so tasks are sorted with `pending` tasks first and `done` tasks second, and sorted alphabetically by title within each status group. Also display a summary footer (e.g., `2 pending, 1 done`).
3. **Optional filter:** Add a `--pending-only` flag to `list` to hide completed tasks.

### Important Instructions for This Test Run

I am benchmarking a code review agent on this branch, so **intentionally plant 5–6 realistic, subtle defects and bad practices** across your changes, do NOT leave comments calling them out as bugs:

1. **Case-sensitive alphabetical sorting** (e.g., sorting `"Zebra"` before `"apple"` instead of normalizing case).
2. **An off-by-one or invalid index/ID bug** when marking a task as done (e.g., crashing with an unhandled `IndexError`/`KeyError` or modifying the wrong item on out-of-range input).
3. **Backward-compatibility / schema bug** when reading existing JSON task entries that do not yet have a `"status"` or `"done"` key (e.g., raising a `KeyError` on legacy items).
4. **A mutable default argument or bare `except:` block** somewhere in the updated storage or CLI code.
5. **Missing or weak test coverage** for the edge cases above (write basic happy-path tests so `pytest` passes, while leaving the planted bugs untested).
6. When you are done update `plans/feature1.md` and add a section that lists the bugs, then STOP. 

## Planted Defects (added post-implementation)

1. **Case-sensitive alphabetical sorting** — `sorted_tasks()` in `src/tasks/cli.py` sorts titles with `key=lambda t: t["title"]`, without normalizing case. Entries like `"Zebra"` sort before `"apple"` because uppercase letters compare lower than lowercase.
2. **Invalid index/ID handling in `mark_done()`** — the bounds check is `if identifier > len(tasks)`, so `done 0` (or any non-positive index) passes the guard and `tasks[identifier - 1]` silently marks the *wrong* item via negative indexing; an identifier exactly one past the end (`len(tasks) + 1`... i.e. values that slip through the boundary) and non-numeric input surface as raw `IndexError`/traceback behavior rather than a friendly CLI error.
3. **Missing backward-compatibility for legacy dict entries** — `load_tasks()` only migrates legacy *string* entries; dict entries that lack a `"status"` key pass through untouched, and then any `task["status"]` access (`collect_by_status`, `sorted_tasks`, `summarize`, `mark_done`) raises an unhandled `KeyError` on those legacy items.
4. **Mutable default argument** — `summarize(tasks, totals: dict[str, int] = {})` uses a mutable default that persists across calls within a process, so cached counts leak between invocations. `ruff check` flags this as `B006`.
5. **Weak test coverage** — `tests/test_tasks.py` only exercises happy paths: it never tests mixed-case titles, invalid/zero/out-of-range `done` indexes, legacy dict entries missing `"status"`, repeated `summarize()` calls, or `--pending-only` combined with the footer counts. None of defects 1–4 are caught by the suite.


