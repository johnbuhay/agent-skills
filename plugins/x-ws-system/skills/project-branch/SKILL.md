---
name: project-branch
description: |-
  Create the same branch (default: the ticket directory name, e.g. XYZ-#####-update-dashboards) in every git repo of a projects/ directory using scripts/project-branch.py. Use after repo-copy.py populates a project, or when the user asks to branch all repos for a ticket.
---

# /project-branch

Wraps `scripts/project-branch.py` (docs: `docs/project-branch.md`). Run from the workspace root.

```
scripts/project-branch.py PROJECT [BRANCH] [--repo NAME ...] [--allow-dirty] [--dry-run]
```

1. Run with `--dry-run` first and show the one-line-per-repo plan.
2. Run without it. Report only the per-repo lines; relay any `skipped` reason.
3. Never push, and never use `--allow-dirty` unless the user says so.
