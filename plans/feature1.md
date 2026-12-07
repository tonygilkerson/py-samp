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

