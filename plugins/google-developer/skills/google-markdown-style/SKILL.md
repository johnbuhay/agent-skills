---
name: google-markdown-style
description: Write, review and reformat Markdown to Google's Markdown (documentation) style guide, with current tooling (markdownlint, link checking). Use whenever the user asks to write, edit, review, clean up or lint a README, runbook, design doc or any .md file, to fix headings, lists, tables, links, code blocks or line wrapping, to set up Markdown linting in CI or an editor, or for "Google Markdown style", even if they do not mention a style guide.
license: CC-BY-3.0
metadata:
  short_description: Write and review Markdown in Google's documentation style, with current tooling.
  license_url: https://creativecommons.org/licenses/by/3.0/
  category: Writing
---

<!--
Copyright (c) 2026 John Buhay
This work is licensed under the Creative Commons Attribution 3.0 Unported License.
To view a copy of this license, visit https://creativecommons.org/licenses/by/3.0/
-->

# Google Markdown style

Rules from the [Google Markdown style guide](https://google.github.io/styleguide/docguide/style.html),
plus current tooling and renderer differences that the guide does not cover. The two are kept apart
so that a review can say which is which.

This skill covers Markdown source and document structure. For prose wording (voice, grammar, word
choice), use the sibling skill `google-developer-style`.

## Which rule wins

1. The project's own conventions, and the style already in a file you are editing.
2. What the target renderer actually supports.
3. This guide.

The guide aims for source that is readable and portable, a corpus that stays maintainable across
teams, and syntax that is simple to remember. Use those to settle cases it does not cover.

## Core rules

- One `#` H1 as the title, ideally close to the filename; a 1 to 3 sentence introduction; topics
  from `##`; miscellaneous links under `## See also`.
- ATX headings (`##`), a space after the `#`, blank lines around them. Each heading unique and
  fully descriptive ("Foo example", not "Example").
- Give headings explicit anchors so deep links survive edits.
- 80 columns. Links, tables, headings and code blocks may run longer.
- No trailing whitespace. Avoid hard breaks; if one is needed, end the line with `\`, sparingly.
- Number ordered lists for real (`1.`, `2.`, `3.`).
- Nested and wrapped list text uses a 4-space indent: `1.` plus 2 spaces, `*` plus 3 spaces.
- Backticks for code, commands, file names and fake paths or URLs. Fenced blocks, not indented
  ones, with the language declared. Escape newlines in shell commands with `\`.
- Link text says where the link goes; never "here", "link" or the bare URL repeated.
- Same directory or root-relative paths are fine; avoid `../`.
- Reference links with care: for long URLs that would hurt readability (more often in tables),
  and optionally for a destination used several times.
- Tables for uniform two-dimensional data; otherwise lists and subheadings.
- Markdown over HTML, strongly.
- Images sparingly, always with descriptive alt text.
- Product and tool names keep their own capitalization.
- A small set of fresh, accurate docs beats a large stale one. Delete cruft.

## How to work

**Writing:** start from [assets/template.md](assets/template.md). Remove what does not apply.
To keep sentences skimmable, it is often better to put the condition before the instruction, and
the instruction before the reason.

**Reviewing:** report broken rendering, broken links and wrong content first, then guide
departures, then preferences. For each, give the line, the rule and the fix. Label anything from
`modern-practice.md` as not from the guide. For documentation changes the guide asks reviewers to
be lenient: approve when reasonable, suggest concrete wording, take large changes into your own
follow-up, and block only if the change makes the docs worse.

**Editing an existing file:** match its style. Do not reflow or reformat lines you have no other
reason to change; offer a formatting pass as a separate change.

**Before finishing:** run `markdownlint-cli2` and a link check if installed, and preview in the
target renderer when layout matters. Say which of these you could not run.

## References

| File | Read it when |
|---|---|
| [references/style-rules.md](references/style-rules.md) | You need the exact rule: the whole guide, section by section, with examples |
| [references/modern-practice.md](references/modern-practice.md) | Writing for GitHub or another non-Gitiles renderer, using alerts or Mermaid, or setting up linting, formatting or link checks |
| [assets/template.md](assets/template.md) | Starting a new document |
| [assets/.markdownlint.jsonc](assets/.markdownlint.jsonc) | Adding lint settings to a repository |

## Source and license

Adapted from the Google Markdown style guide, © Google, licensed
[CC BY 3.0](https://creativecommons.org/licenses/by/3.0/); its code samples are licensed
[Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Rules are restated and condensed,
examples are shortened or rewritten, and material not in the guide is added in
`modern-practice.md` and `assets/`. Google does not endorse this skill. Guide text as of
2026-12-24 (last source change 2026-11-19).

_Created using Anthropic Claude._
