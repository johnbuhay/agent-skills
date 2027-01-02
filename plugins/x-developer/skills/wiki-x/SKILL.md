---
name: wiki-x
description: Private wiki backing the house-rule x-*-style skills (Makefile, Terragrunt, YAML — formats Google publishes no guide for). Covers Make purpose/targets/recipes/variables/portability, Make versus task runners, Terraform state and modules, Terragrunt shared configuration and the DRY/live repository pattern, YAML implicit typing and anchors/aliases/merge keys, and declarative config-as-code as a cross-cutting theme. Use when asked what a Makefile, Terragrunt or YAML concept means or why a house rule exists. For writing or reviewing code, prefer x-makefile-style, x-terragrunt-style or x-yaml-style.
---

# wiki-x

A small, interlinked wiki in our own words. [index.md](index.md) lists every page with a
one-line summary. [sources.md](sources.md) lists what each page cites.

## Answering a question

1. Read `index.md`, then only the pages that bear on the question, following their
   Related links (some name a `wiki-craft` page for a broader idea; skip it if that skill is not installed).
2. Name the page and its source for anything that matters.
3. Say when the wiki does not cover it, and label your own knowledge as yours.
4. For the exact rule or tool behavior, read the matching `x-*-style` skill or the source.

## History

These pages started life in `wiki-style` (the make-*, terraform-*, terragrunt-* and
yaml-* sections, built 2026-12-24/25) and moved here on 2026-12-29 when the `x-developer`
plugin gave the three house-rule skills their own agent and plugin (D66) — a dedicated
wiki fit that split better than sharing one with the Google-style wiki. Four new pages
were added at the same time (`make-vs-alternatives`, `terragrunt-dry-and-live-repo-pattern`,
`yaml-anchors-aliases-and-merge-keys`, `declarative-config-as-code`) to go beyond what the
skills themselves state.

## Licence

Make, Terraform/Terragrunt and YAML sources are a mix of open specifications (the YAML
spec), vendor documentation (Terragrunt docs, Google Cloud's Terraform best practices,
HashiCorp's style guide) and practitioner articles, each cited per page; none claim a
blanket open license the way the Google style guides do. `declarative-config-as-code` is
original synthesis citing ideas already sourced in `wiki-craft`.

_Created using Anthropic Claude._
