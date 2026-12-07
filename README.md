# py-samp

A sample python project

Tiny CLI task-list app. Tasks are saved to `task-data.json` in the project root.

## Usage

```bash
uv sync                 # set up the environment
uv run tasks add "Buy groceries"
uv run tasks list
```

### Marking a task as done

Use the `done` command with the 1-based task number shown by `list`:

```bash
uv run tasks list
# 1. [ ] Buy groceries
# 2. [ ] Walk the dog
# 3 pending, 0 done

uv run tasks done 2
# Marked task 2 as done.
```

Done tasks are listed after pending ones and marked with `[x]`. To hide them entirely, use `--pending-only`:

```bash
uv run tasks list --pending-only
```