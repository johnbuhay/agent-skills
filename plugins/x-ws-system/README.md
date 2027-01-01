# x-ws-system

## Install

```text
/plugin install x-ws-system --marketplace johnbuhay/agent-skills
```

Needs Claude Code 2.1.275 or later.

A Claude Code plugin marketplace with one self-contained plugin: `x-ws-system`, a rewrite
of this workspace's `workspace-maintainer` agent plus the 10 skills it preloads
(`git`, `tool-install`, `pipx-repair`, `repo-sync`, `project-branch`, `epics`, `work-log`,
`plugin-marketplace-update`, `confluence-sync`, `prom-sample`), and `wiki-ws`, a 10-page
private wiki on workspace/tooling-maintenance practice for depth beyond the skills'
short rules.

**Status (2026-12-31):** passes `claude plugin validate`. Loaded standalone with
`claude --plugin-dir`, the `workspace-maintainer` agent preloads exactly its 11 skills
(the 10 above plus `wiki-ws`) and no others, and can read `wiki-ws/index.md` and its
pages. Not reviewed by a person; not submitted anywhere.

## Local extensions

This plugin holds only the general side. Company-specific agents, config and notes live
in git-ignored `*-work-*` files. They may extend this plugin; nothing here depends on them.

## What is included

| Plugin | Agent | Skills |
|---|---|---|
| `x-ws-system` | `workspace-maintainer` (scrubbed copy, see above) | `git`, `tool-install`, `pipx-repair`, `repo-sync`, `project-branch`, `epics`, `work-log`, `plugin-marketplace-update`, `confluence-sync`, `prom-sample` (straight copies), plus `wiki-ws` (10 pages, read on demand). |

The 10 skills are copies of the workspace's own `.claude/skills/` content (D50 reasoning:
a copy, not a link). The workspace copies stay the source; re-copy here after editing
them there. `confluence-sync` and `prom-sample` are config-profile-driven and already
company-neutral in the workspace itself (verified during this rewrite); no scrubbing
was needed for the skills, only for the agent file.

## wiki-ws: scope and sourcing

Ten new pages built 2026-12-31 for this rewrite (D67): repo-cache-and-mirroring-strategy,
git-worktree-workflow-design, tool-version-pinning-mise-vs-homebrew,
cli-tool-repair-and-python-venv-hygiene, claude-code-plugin-and-marketplace-mechanics,
dry-run-first-and-safe-automation, docs-as-code-progress-and-decisions-logs,
personal-knowledge-sync-and-publishing, workspace-layout-and-naming-conventions, and
profile-driven-config-for-reusable-tooling. Sources are mostly commercially copyrighted
practitioner books (Kief Morris's *Infrastructure as Code*, *The Pragmatic Programmer*,
the Google SRE books, *Accelerate*) restated in original wording, plus a few openly
licensed references (*Pro Git*, the Twelve-Factor App methodology, Anthropic's own
product docs) — see `wiki-ws/sources.md` and each page's own "Sources" section.

## Trying it

Same restriction as the workspace's other toolkits: a local `claude plugin marketplace
add ./` is refused where an enterprise policy restricts marketplace sources. Load it directly for one
session instead:

```bash
claude --plugin-dir ./plugins/x-ws-system
```

Verified this way: `claude plugin validate` passes; asking the agent to launch the
`x-ws-system:workspace-maintainer` subagent via `Task` and report which skills' content
was already in its context (no `Skill` call) confirmed all 11 skills preloaded and
nothing else; the same session read `wiki-ws/index.md` and a page and quoted its
summary line verbatim.

## Not verified

- No person has reviewed the 10 wiki pages for technical accuracy beyond the checks
  done while building this.
- `claude plugin install`/marketplace-based install was not exercised (blocked by
  enterprise policy for a local path); only `--plugin-dir` was verified.
- The live test ran from inside the workspace itself, where a skill of the same name
  also exists at `.claude/skills/wiki-ws/`; Claude Code may resolve same-named skills
  to the ambient project copy rather than the plugin's bundled copy. The two are
  byte-identical by construction (copied, not diverged), so this does not affect
  correctness here, but it means the live test did not exclusively exercise the
  plugin's own packaged files for `wiki-ws`.

## Before sharing

There is no `LICENSE` or icon (submission-only gaps, same as the other toolkits in this
workspace). `projects/` is ignored by the workspace repository, so this directory is not
under version control until it gets its own repository.

Created using Anthropic Claude. Keep on internal versions until a person has reviewed and
verified the content.
