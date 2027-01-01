---
name: wiki-craft
description: Private wiki of software-craftsmanship and software-engineering concepts (simple design, technical debt, SOLID, component cohesion and coupling, Clean/Hexagonal Architecture, Domain-Driven Design, design patterns, ADRs, TDD, test doubles, the test pyramid, property-based and mutation testing, legacy code, refactoring, contract testing, pairing and mobbing, trunk-based development, continuous delivery, code review, estimation, Definition of Done, DORA metrics), distilled in original words from classic software-engineering texts and named industry research. Use when asked what a software-engineering concept means, where it comes from, or for guidance deeper than the software-craftsmanship skill gives. For writing or reviewing code day to day, prefer software-craftsmanship (and the language skills built on it).
---

# Craft wiki

A small, interlinked wiki in our own words. [index.md](index.md) lists every page with a
one-line summary. [sources.md](sources.md) lists what each page draws on.

## Answering a question

1. Read `index.md`, then only the pages that bear on the question, following their Related
   links.
2. Answer from the pages, naming the page and its source book/author for anything that
   matters.
3. Say when the wiki does not cover it. Label your own knowledge as yours, not the cited
   author's.
4. For the author's exact wording, or anything disputed, read the source itself — these
   pages restate ideas, they are not a substitute for the books they cite.

## Why original wording, not quotes

Unlike `wiki-sre` (CC BY-NC-ND) or the `google-*-style` skills (CC BY), most of what this
wiki covers comes from commercially copyrighted books (Clean Code, Clean Architecture,
Domain-Driven Design, Refactoring, Design Patterns, Test-Driven Development By Example,
Working Effectively with Legacy Code, Extreme Programming Explained, Continuous Delivery,
Accelerate, and others) with no open license at all. Concepts and named ideas (SOLID, the
Dependency Rule, ubiquitous language, characterization tests) are not themselves
copyrightable — only an author's specific expression is — so these pages restate the ideas
in new words and cite the originating book and author, the way any course, blog or
conference talk discusses them. No verbatim text or code listings from these books are
reproduced here.

## Task skills

`software-craftsmanship` preloads short, immediately-usable rules and links here for depth.
No task skill is specific to this wiki; it exists to be read on demand, the same way
`wiki-sre` backs the `sre-*` skills.

## Keeping it current

- One concept per page: summary line, Key ideas, How to apply, Watch out for, Related,
  Sources.
- Update the pages, `index.md` and `sources.md` together, and add a line to the log below.

## Log

- 2026-12-29: built (28 pages) alongside the `software-craftsmanship` plugin
  (`projects/software-craftsmanship-toolkit/`), at the user's request to make the skill
  "super useful" with the concepts and strategies an expert should know.

_Created using Anthropic Claude._
