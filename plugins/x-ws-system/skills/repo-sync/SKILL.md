---
name: repo-sync
description: Sync the local repo cache under repos/ from origin with scripts/repo-sync.py. Use first, before any other checks, when the user says "sync the repo", "sync the repos", "sync my repos", "update the repo cache" or wants to start the day with fresh clones.
---

# /repo-sync

Wraps `scripts/repo-sync.py` (docs: `docs/repo-sync.md`). Run from the workspace root.

```
scripts/repo-sync.py [--dry-run] [--repo OWNER/NAME ...]
```

Run the script directly: its `uv run` shebang supplies PyYAML, so `python3 scripts/repo-sync.py` fails.

1. Run with `--dry-run`, then without it.
2. Report the counts, the updated repos, and any `failed`, `skipped` or `aborted` reason.
3. Mention orphans in one line. Never use `--prune` or `--delete` unless the user asks.
4. Afterwards, check the workspace repo itself (`git fetch`, then `git status -sb`) and say
   whether it is behind origin. Do not pull, commit or stash unless the user asks.
