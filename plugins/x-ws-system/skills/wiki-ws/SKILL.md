---
name: wiki-ws
description: Private wiki backing the workspace-maintainer agent and its skill bundle. Covers repo-cache mirroring, git worktree workflow design, tool-version pinning (mise vs Homebrew), CLI tool repair and Python venv hygiene, Claude Code plugin/marketplace mechanics, dry-run-first safe automation, docs-as-code progress/decisions logs, personal knowledge sync and publishing, workspace layout/naming conventions, and profile-driven config for reusable tooling. Use when asked what a workspace-maintenance concept means or why a convention exists. For running the actual tools, prefer the matching skill (git, repo-sync, tool-install, pipx-repair, confluence-sync, epics, work-log, project-branch, plugin-marketplace-update, prom-sample).
---

# wiki-ws

A small, interlinked wiki in our own words, built for `workspace-maintainer`.
[index.md](index.md) lists every page with a one-line summary. [sources.md](sources.md)
lists what each page cites.

## Answering a question

1. Read `index.md`, then only the pages that bear on the question, following their
   Related links.
2. Name the page and its source for anything that matters.
3. Say when the wiki does not cover it, and label your own knowledge as yours.
4. For the exact script flags or current tool behavior, read the matching skill or
   run `<tool> --help` rather than relying on the wiki alone — the wiki covers the
   underlying practice, not the specific CLI surface.

## Scope and neutrality

This wiki is part of the `x-ws-system` plugin and is company-neutral by design: no
page names a specific organization, ticket tracker instance, or wiki space. Any
company- or project-specific extension of this agent (its data, its config profiles)
reads from this wiki, never the reverse — see `workspace-maintainer.md`'s "Local
extensions" section.

## License

Sources are a mix of commercially copyrighted practitioner books and articles (no
open license) and a few openly licensed references (`Pro Git`, the Twelve-Factor
App methodology, Anthropic's own product docs). Every page restates a concept in
original wording; see `sources.md` for the full licensing note.

_Created using Anthropic Claude._
