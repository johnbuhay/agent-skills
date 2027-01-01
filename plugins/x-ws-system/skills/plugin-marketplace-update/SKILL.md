---
name: plugin-marketplace-update
description: Check whether the Claude Code plugins installed from a plugin marketplace are current and update the outdated ones, using scripts/plugin-marketplace-update.py. Use when the user asks if their plugins or skills from the registry are up to date, wants to pull plugin updates or new registry releases, or asks to refresh the marketplace.
---

# /plugin-marketplace-update

If a `*-work-*.md` file is beside this one, read it first: it names the marketplace to check.

Wraps `scripts/plugin-marketplace-update.py` (docs: `docs/plugin-marketplace-update.md`). Run from the workspace root.

```
scripts/plugin-marketplace-update.py [status|update] [--refresh] [--yes] [--marketplace NAME]
```

1. Run `scripts/plugin-marketplace-update.py status --refresh` and show the one-line-per-plugin result (exit 1 means something is outdated).
2. If plugins are outdated, show `update` (dry run) and ask before running `update --yes`.
3. After updating, tell the user the new versions load only in a new session (restart `claude`, or start a new session in the desktop app). Do not claim the current session has them.
4. Never edit `~/.claude/settings.json` or install or remove plugins from here.
