---
name: epics
description: >
  Manage the projects/ directories from the Jira epics selected by a profile. Lists the
  profile's epics, creates a directory per open epic (plus a subdirectory for each ticket
  assigned to the user and in progress), and clears directories whose epics are completed.
  The first argument is the profile name (for example `sre`); everything company- or
  team-specific lives in config/epics/PROFILE.yaml. Use when the user asks to sync, set up,
  list, or clean up project directories for their epics, or to see which epics have completed.
argument-hint: "<profile> <list|create|clear> [options]"
---

# /epics

Keeps a projects directory in step with Jira epics using `scripts/epics.py` (docs: `docs/epics.md`). The skill and script are company-neutral. The Jira site, authentication, which epics count, and status names come from a **profile**: `config/epics/<profile>.yaml`. Jira is only ever read. Run everything from the workspace root.

```
scripts/epics.py profiles
scripts/epics.py PROFILE list   [--all] [--json]
scripts/epics.py PROFILE create [--all-epics | --epic KEY ...] [--dry-run] [--yes]
scripts/epics.py PROFILE clear  [--include-cancelled] [--force] [--dry-run] [--yes]
```

`/epics sre list` means profile `sre`, command `list`. If the user gives no profile, run `scripts/epics.py profiles` and ask which one (if there is exactly one, confirm it rather than assuming). If the user wants to set up a new company or team, create `config/epics/<name>.yaml` from `docs/epics.md`; do not edit the script.

## Rules

1. **Always preview first.** Run `create` or `clear` with `--dry-run`, show the user the plan, and only run again with `--yes` after they confirm. Your shell has no terminal, so without `--yes` the script refuses to apply anything, by design.
2. **`clear` deletes directories permanently.** Confirm against the plan the user saw. Only directories whose epics are all in the profile's `completed_statuses` qualify. Epics that are closed but not completed (for example Cancelled or Duplicate) are kept unless the user explicitly asks for `--include-cancelled`.
3. **Never add `--force` on your own.** `BLOCKED` means the epic still has open child issues, or the directory holds git work that exists nowhere else (uncommitted changes, local commits not on any remote, stashes). Show the user each `!` reason, let them resolve it, and use `--force` only if they explicitly say to delete anyway.
4. Only directories containing `.epic.json` are managed. Never delete anything else under the projects directory, and do not delete by hand what `clear` reports as kept or blocked.
5. Never print or log credentials. Authentication is configured in the profile; if the script reports an auth problem, relay its message (it carries the profile's setup hint).
6. Keep company specifics out of the script and this skill. Put them in the profile.

## Commands

### list
Shows the profile's open epics with status, assignee and local directory (`-` means none). `--all` adds epics in the done status category. Use it to answer "what epics are open", "which have directories", or "who owns X".

### create
By default creates directories only for open epics **assigned to the user**; `--all-epics` covers every open epic of the profile and `--epic KEY` picks specific ones. Inside each epic directory it creates `<TICKET>-<short-words>/` for every ticket assigned to the user in the profile's `ticket_status` whose parent chain reaches that epic.

- Directory names are 2-3 lowercase words joined by hyphens, suggested from the epic summary. The user can choose their own with `names: {EPIC-KEY: my-name}` in the profile; giving several epics the same name makes them share one directory. After editing, rerun the dry-run.
- If two epics would get the same suggested name the script stops and asks for `names:` entries; it never merges silently.
- An existing directory with the planned name but no `.epic.json` is adopted (only the metadata file is added).
- Tickets are skipped, with the reason printed, when they have no parent epic, belong to an epic outside the profile, or their epic has no directory. Relay these skips; they are not errors.
- Rerunning is safe: existing directories are left alone.

### clear
Classifies every managed directory as `clear`, `BLOCKED` or `keep`, with its epic status and size, then deletes the `clear` ones after confirmation. A directory shared by several epics is cleared only when all of them are completed.

## Typical flows

- "Set up my directories for sre": `create --dry-run`, show plan, ask, then `create --yes`.
- "What can I clean up?": `clear --dry-run`, summarise, ask, then `clear --yes`.
- "Add the epic ABC-123": `create --epic ABC-123 --dry-run`, confirm, `--yes`.
