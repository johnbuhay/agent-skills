---
name: wiki-sre
description: Private wiki of site reliability engineering concepts, strategies and processes (SLIs, SLOs, error budgets, alerting, on-call, incidents, postmortems, toil, overload, load balancing, cascading failures, data integrity, releases, canaries, launches, team engagement, training), distilled from Google SRE materials. Use when asked what an SRE concept means, how a practice works, what the SRE book or workbook says, or to cite SRE guidance. For doing a task, prefer the sre-* task skills, which link here.
---

# SRE wiki

A small, interlinked wiki in our own words. [index.md](index.md) lists every page with a one-line
summary. [sources.md](sources.md) lists what was read.

## Answering a question

1. Read `index.md`, then only the pages that bear on the question, following their Related links.
2. Answer from the pages, naming the page and giving its source URL for anything that matters.
3. Say when the wiki does not cover it. Label your own knowledge as yours, not as Google's.
4. For exact wording, numbers that will drive a decision, or anything disputed, read the source URL.

## Task skills

`sre-slo`, `sre-incident-response`, `sre-toil-and-load`, `sre-system-design`, `sre-safe-change`,
`sre-team-practice`.

## Keeping it current

- One concept per page: summary line, ideas, how to apply, watch out for, Related, Sources.
- When adding a source, update the pages it affects, `index.md` and `sources.md`, and add a line to
  the log below. Prefer the later source where they disagree, and say that they do.
- Put anything not from a source under "Since publication (not from the sources)".
- A second edition of the SRE Book is announced on sre.google. It is not included.

## Log

- 2026-12-24: built from the SRE Book, the SRE Workbook and linked sre.google resources.

## Licence

The SRE books are © Google, CC BY-NC-ND 4.0 (some Art of SLOs material is CC BY 4.0). These are
private study notes restating ideas in new words. Do not publish or share them outside this private
workspace without IP Legal approval. Google does not endorse them.

_Created using Anthropic Claude._
