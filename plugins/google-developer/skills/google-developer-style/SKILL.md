---
name: google-developer-style
description: Write, edit and review technical documentation following the Google developer documentation style guide, including voice and tone, grammar, punctuation, formatting, code and UI text, accessibility, global and inclusive writing, numbers and dates, and the word list. Use when writing or reviewing developer docs, READMEs, API reference, tutorials, procedures or release notes, when asked for "Google style", or to check a term, capitalization or punctuation choice.
license: CC-BY-4.0
metadata:
  short_description: "Write and review developer docs in the Google documentation style."
  license_url: https://creativecommons.org/licenses/by/4.0/
  category: "Writing"
---

<!--
Copyright (c) 2026 John Buhay
This work is licensed under the Creative Commons Attribution 4.0 International License.
To view a copy of this license, visit https://creativecommons.org/licenses/by/4.0/
-->

# Google developer documentation style

A condensed, reworded working copy of the
[Google developer documentation style guide](https://developers.google.com/style),
taken 2026-12-24. This skill is not made or endorsed by Google.

## Which rule wins

1. The project's own style and terms.
2. This guide.
3. Merriam-Webster for spelling, the Chicago Manual of Style for general style,
   the Microsoft Writing Style Guide for technical style.

These are guidelines. Depart from them when that helps the reader, and then stay
consistent through the document.

## The rules that matter most

**Tone and content**
- Conversational and friendly, without being frivolous.
- Don't pre-announce features or content.
- Write descriptive link text.
- Write for accessibility and for a global audience.

**Language**
- Address the reader as "you", not "we".
- Use active voice and make clear who acts.
- Use standard American spelling and punctuation.
- Put conditions before instructions: "To stop the job, click **Cancel**."

**Formatting**
- Sentence case for titles and headings.
- Numbered lists for sequences, bulleted lists for most others, description
  lists for paired data.
- Serial commas.
- Code font for code-related text; bold for UI elements.
- Unambiguous dates.
- Alt text on images; high-resolution or vector images where practical.

## How to use this skill

**Drafting:** apply the rules above, then read the reference file for what you
are writing.

**Reviewing:** check against the references that apply. Report each issue with
the location, the rule, and a suggested rewrite. Separate clear breaches from
preferences. Don't rewrite text the user didn't ask you to change.

**One term:** search `references/word-list.md`; don't load the whole file.

```bash
grep -i '^- \*\*allowlist' references/word-list.md
```

## Reference files

| File | Read when |
|---|---|
| `references/language-and-grammar.md` | tone, voice, tense, pronouns, abbreviations, capitalization, punctuation |
| `references/formatting.md` | headings, lists, tables, images, notices, Markdown and HTML |
| `references/code-and-interfaces.md` | code, commands, placeholders, API reference, filenames, procedures, UI |
| `references/audience-and-data.md` | accessibility, inclusion, translation, links, numbers, units, dates, names |
| `references/word-list.md` | choosing or spelling a specific term |

## Automated checks

[Vale](https://vale.sh) with the community
[Google package](https://github.com/vale-cli/Google) catches many mechanical
issues. It is not Google's and doesn't cover the whole guide, so review by
reading too. Add `.vale.ini` to the project:

```ini
StylesPath = .vale/styles
Packages = Google

[*.md]
BasedOnStyles = Vale, Google
```

Then download the package once with `vale sync` and run `vale docs/`. Put both
behind a `make` target so people and CI run the same check.

## Source and license

Adapted from the Google developer documentation style guide, used under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The text here is
condensed and reworded; the source pages are authoritative and change often.
Each reference section links to its page, and
[What's new](https://developers.google.com/style/whats-new) lists changes.

_Created using Anthropic Claude._
