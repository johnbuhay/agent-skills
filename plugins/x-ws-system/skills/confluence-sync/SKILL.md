---
name: confluence-sync
description: Mirror workspace markdown (ops, projects, docs, notes) into the user's personal Confluence space as a page tree using scripts/confluence-sync.py. Use when the user asks to sync, publish, push or update notes, docs, incident reports or investigations to Confluence, to remove a page from Confluence, or to see what would be published.
---

# confluence-sync

Wraps `scripts/confluence-sync.py` (see `docs/confluence-sync.md`). Config is `config/confluence-sync.yaml`
(git-ignored, holds the space key; template `config/confluence-sync.example.yaml`); state is
`config/.confluence-sync-state.json` (git-ignored). Credentials come from `~/.netrc`
(`machine <subdomain>.atlassian.net`), never from the repo.

## Workflow

1. **Dry run first, always**: `./scripts/confluence-sync.py --only <path>` (no network, no writes). Show the
   count line plus any `conflict`, `skipped ... possible secret` and `removed` lines (`-v` for notes).
2. **Review the content, not just the plan.** Incident and investigation files can carry names, PagerDuty
   data or customer detail; the space is readable by everyone with access to it. Say so, and point out
   anything that looks sensitive before applying.
3. **Apply only on an explicit go-ahead naming the path**, one directory at a time:
   `./scripts/confluence-sync.py --only <path> --apply --yes` (`--yes` because the shell has no TTY; the
   user's instruction is the confirmation). `--only` also creates missing ancestor section pages.
4. Afterwards re-run the dry run: it should show only skips. Report created/updated/failed counts and
   anything the user should open and check (link rewriting, tables, code blocks).

## Things learned in use

- **Title conflicts.** Confluence titles are unique per space, wherever a page sits. If a page with the same
  title exists and does not carry the `workspace-sync` label, the sync reports `conflict` and writes nothing.
  Moving that page does not help. Offer: rename the existing page; label it so the tool adopts (and
  overwrites) it; or, if the user wants, change the title strategy. Do not add a title prefix unless asked.
- **The user edits `exclude` in the config themselves** (for example `docs/keychain*`). Treat the list as
  theirs: do not remove entries; add one only when asked.
- **Colliding file names** (`report.md`, `README.md` variants) get their full workspace path as page title.
- **Skipped by design:** git checkouts under `projects/` and `ops/` (for example a `service-mesh/` clone),
  `_archive`, `.claude`, `.venv`, and files that look like they hold a secret. Report these, do not override.
- **Removing a page:** the script has no single-page delete. The tool only trashes (recoverable) removed
  files with `--prune --apply` on a *full* run, which would also create every other pending page. For one
  page: add it to `exclude`, trash it through `Confluence.trash_page` from `scripts/confluence_lib`, delete
  its entry from the state file, and confirm with a dry run. State this to the user first. A `--trash PATH`
  flag would make this a one-liner (not built yet).
- **Not yet exercised live:** page updates and moves (only create, label and the space lookup have run
  against the real site). The first real update or move should be a single file, then verified.
- Never put tokens in the config, state, docs or chat; use a helper script or `~/.netrc` only.
