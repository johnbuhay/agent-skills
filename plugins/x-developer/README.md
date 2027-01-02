# x-developer

## Install

```text
/plugin install x-developer --marketplace johnbuhay/agent-skills
```

Needs Claude Code 2.1.275 or later.

A Claude Code plugin marketplace with one self-contained plugin: `x-developer`, an agent
for the three house-rule formats Google publishes no style guide for (Makefile,
Terragrunt, YAML), plus `wiki-x`, a 12-page private wiki for depth beyond the three
skills' short rules.

**Status (2026-12-29):** passes `claude plugin validate`. Loaded standalone with
`claude --plugin-dir`, the `x-developer` agent preloads exactly its three skills (and no
others), and can read `wiki-x/index.md` and its pages. Not reviewed by a person; not
submitted anywhere.

## Why this plugin exists, separate from google-developer

Three skills in this workspace are named `x-*-style` instead of `google-*-style` because
they document house rules, not a published Google guide (D55/D56): `x-makefile-style`,
`x-terragrunt-style`, `x-yaml-style`. Until now they were preloaded by the `google-developer`
agent alongside the twelve real `google-*-style` skills. This plugin gives them their own
agent and their own wiki, so `google-developer` can describe itself purely as "Google's
published style guides" with no asterisk, and the three house-rule formats get an agent
whose name and scope match what they actually are.

`google-developer`'s `skills:` list, description and plugin were all updated the same day
to drop the three `x-*-style` skills (version 0.3.0 → 0.4.0 in `google-toolkit`); see its
own README and `docs/decisions.md` D66.

## What is included

| Plugin | Agent | Skills |
|---|---|---|
| `x-developer` | `x-developer` | `x-makefile-style`, `x-terragrunt-style`, `x-yaml-style` (preloaded), plus `wiki-x` (12 pages, read on demand). |

Both are copies of the workspace's own `.claude/agents/x-developer.md` and
`.claude/skills/` content (same reasoning as D50: a copy, not a link). The workspace
copies stay the source; re-copy here after editing them there.

## wiki-x: scope and sourcing

`wiki-x` moved out of `wiki-style` (where these eight pages lived since D52/D54/D55) to
give the three house-rule skills a dedicated wiki, plus four new pages added the same
day: `make-vs-alternatives` (Make versus task runners like Just/Task), `terragrunt-dry-and-
live-repo-pattern` (Gruntwork's modules/live repository split), `yaml-anchors-aliases-and-
merge-keys` (a YAML feature the original page didn't cover), and `declarative-config-as-code`
(a cross-cutting page tying all three formats to the same duplication/drift risks code has,
linking out to `wiki-craft`). Sources are a mix of open specifications (the YAML spec),
vendor documentation (Terragrunt, Google Cloud's Terraform best practices, HashiCorp's
style guide) and practitioner articles — see `wiki-x/sources.md` and each page's own
"Sources" section.

## Trying it

Same restriction as `google-toolkit` and `software-craftsmanship-toolkit`: a local
`claude plugin marketplace add ./` is refused where an enterprise policy restricts marketplace sources.
Load it directly for one session instead:

```bash
claude --plugin-dir ./plugins/x-developer
```

Verified this way: `claude plugin validate` passes; asking the agent to launch the
`x-developer:x-developer` subagent via `Task` and report which skills' content was
already in its context (no `Skill` call) confirmed all three skills preloaded and nothing
else; the same session read `wiki-x/index.md` and quoted a page's summary line, matching
the file verbatim.

## Not verified

- No person has reviewed the 12 wiki pages for technical accuracy beyond the checks done
  while building this.
- `claude plugin install`/marketplace-based install was not exercised (blocked by
  enterprise policy for a local path); only `--plugin-dir` was verified.

## Before sharing

There is no `LICENSE` or icon (submission-only gaps, same as the other toolkits in this
workspace). `projects/` is ignored by the workspace repository, so this directory is not
under version control until it gets its own repository.

Created using Anthropic Claude. Keep on internal versions until a person has reviewed and
verified the content.
