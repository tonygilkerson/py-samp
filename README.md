# py-samp

A sample python project

Tiny CLI task-list app. Tasks are saved to `task-data.json` in the project root.

## Usage

### Basic

```bash
uv sync # set up the environment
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

## Setup for Code Review

* Set `OPENAPI*` env vars, see `.envrc`
* Set open API token in `.envrc.private`, see `.envrc.private.example`

## Prepare for Code Review

```sh
# CLI Help
dagger call review -h

```

The `dry-run` function renders the final model call inputs without executing a review.  The command will collect the following information used to initiate a review and displays it to the user for review.

* **System Prompt:** - Creates a system prompt to give the model some rules about how to conduct the review.
  * Instructs the model on how to respond
  * Provides a review policy, uses `REVIEW.md` if it exist otherwise a default policy is provided.
* **User Prompt:**  - Create a user prompt to request the code review
* **Review Input JSON:** - Performs a `git diff` between the two references provided and formats into a JSON object for the model to consume.

```sh
dagger call review dry-run --base-ref=main --target-ref=feat1  | tee ./.temp/dry-run.md
```

## Perform a Code Review

```sh
<<<<<<< HEAD
dagger call review dry-run --base-ref=main --target-ref=feat1 > ./.temp/code-review.md
```
=======
dagger call review code-review --base-ref=main --target-ref=feat1 | tee ./.temp/code-review.md
```
>>>>>>> main
