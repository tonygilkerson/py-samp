# Demo

* This is a sample Python project, a TODO CLI
  * `main` - ability  to add items to the list
  * `feat1` - adds ability to:
    *  mark an item as done
    *  display items sorted 
    *  display only pending items

* Show `git diff main..feat1`
* Show [REVIEW.md](./REVIEW.md) - auto included in system prompt

## Code Review

* Initialize dagger workspace (not shown)
* Add `code-review` dependency to our workspace (see [dagger.toml](./dagger.toml))

```sh
# list available functions
dagger functions review

# Do a dry-run
dagger call review dry-run --base-ref=main --target-ref=feat1 > .temp/dry-run.md

# Do a code-review (eta ~ 2 min)
dagger call review code-review --base-ref=main --target-ref=feat1 > .temp/code-review.md
```

* show that it has the code-review module installed
* demo dagger function/call -h
* do a dry-run
* do a full code-review
