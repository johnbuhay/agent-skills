# software-craftsmanship

## Install

```text
/plugin install software-craftsmanship --marketplace johnbuhay/agent-skills
```

Needs Claude Code 2.1.275 or later.

A Claude Code plugin marketplace with one self-contained plugin: `software-craftsmanship`,
the language-neutral craftsmanship skill plus `wiki-craft`, a 28-page private wiki for
depth beyond the skill's short rules.

**Status (2026-12-29):** passes `claude plugin validate`. Loaded standalone with
`claude --plugin-dir`, the `software-craftsmanship` skill loads via the `Skill` tool and
can read `wiki-craft/index.md` and every linked page; not reviewed by a person; not
submitted anywhere.

## What is included

| Plugin | Skills |
|---|---|
| `software-craftsmanship` | `software-craftsmanship` (simple design, TDD, SOLID, component cohesion/coupling, code smells and refactoring — the short, load-every-time rules) plus `wiki-craft` (28 pages, read on demand). No agent: the skill is meant to be loaded directly or preloaded by any agent that wants it (`software-developer`, `google-developer`, `silent-cartographer` and others already reference it in the workspace). |

Both are copies of the workspace's own `.claude/skills/software-craftsmanship` and
`.claude/skills/wiki-craft` (same reasoning as D50: a copy, not a link). The workspace
copies stay the source; re-copy here after editing them there.

## wiki-craft: scope and sourcing

The user asked for the `software-craftsmanship` skill to become "super useful," including
"all software engineering concepts and strategies that an expert should know." `wiki-craft`
answers that at the reference-depth tier, in four groups (`index.md` has the full list):

- **Foundations:** the craftsmanship manifesto, simple design, technical debt, DRY/YAGNI/
  KISS/Demeter/composition.
- **Design principles and components:** SOLID (all five, each with a before/after and its
  common misapplication), component cohesion (CCP/CRP/REP), component coupling (ADP/SDP/
  SAP and the I/A metrics).
- **Architecture:** Clean Architecture, Hexagonal/Ports-and-Adapters, DDD strategic and
  tactical patterns, design patterns (GoF), architecture decision records, the Big Ball of
  Mud anti-pattern.
- **Testing and refactoring:** TDD, test doubles, the test pyramid, property-based and
  mutation testing, legacy code and characterization tests, refactoring discipline,
  contract/consumer-driven testing.
- **Process and delivery:** pairing and mobbing, trunk-based development and CI,
  continuous delivery and feature flags, code review practice, estimation, Definition of
  Done, DORA metrics.

**Why original wording, not CC-licensed text (unlike `wiki-sre` or the `google-*-style`
skills):** almost everything here comes from commercially copyrighted books (Clean Code,
Clean Architecture, Domain-Driven Design, Refactoring, Design Patterns, Test-Driven
Development By Example, Working Effectively with Legacy Code, Extreme Programming
Explained, Continuous Delivery, Accelerate, and others) with no open license at all. Named
concepts and ideas (SOLID, the Dependency Rule, ubiquitous language, characterization
tests) are not themselves copyrightable — only an author's specific expression is — so
every page restates the idea in new wording and cites the originating book/author, the way
any course, blog or conference talk discusses these ideas. No sentence-level text, code
listings or diagrams were copied from any source. `sources.md` lists every book, paper and
report cited, and each page's own "Sources" section says which backs which idea. Not legal
advice; this is a judgment call, not a review by IP Legal (unlike `wiki-sre`'s CC
BY-NC-ND exception, which did need one, since that material restates a specific published
book's structure far more closely).

## Trying it

Same restriction as `google-toolkit`: `claude plugin marketplace add ./` is refused where
an enterprise policy restricts marketplace sources (allow-listed sources only). Load it directly for
one session instead:

```bash
claude --plugin-dir ./plugins/software-craftsmanship
```

Verified this way: `claude plugin validate` passes; asking the agent to invoke the
`software-craftsmanship` skill via the `Skill` tool and then read `wiki-craft/index.md`
and a page confirmed the skill loads, the wiki is reachable, and a sampled page's five
`Related` links all resolve to real files (28 pages total, confirmed by file count).

## Not verified

- No person has reviewed the 28 wiki pages for technical accuracy beyond the sampled spot
  checks done while building this.
- `claude plugin install`/marketplace-based install was not exercised (blocked by
  enterprise policy for a local path); only `--plugin-dir` was verified.
- Cross-page "Related" links are not exhaustive; a handful of high-value cross-section
  links were added by hand, not a full link audit.

## Before sharing

There is no `LICENSE` or icon (submission-only gaps, same as `google-toolkit` and
`argoproj-toolkit`). `projects/` is ignored by the workspace repository, so this directory
is not under version control until it gets its own repository.

Created using Anthropic Claude. Keep on internal versions until a person has reviewed and
verified the content.
