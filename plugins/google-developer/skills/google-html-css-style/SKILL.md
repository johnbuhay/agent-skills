---
name: google-html-css-style
description: Write, review and refactor HTML and CSS (including Sass) to Google's HTML/CSS Style Guide, with current standards, accessibility (WCAG 2.2) and tooling (Prettier, Stylelint, HTML validators). Use whenever the user asks to write, fix, review, format or lint HTML, CSS, SCSS, markup, stylesheets, web page templates or class names, or to set up HTML/CSS linting in pre-commit or CI, even if they do not mention Google or a style guide.
license: CC-BY-3.0
metadata:
  short_description: Write and review HTML and CSS in Google's style, with current standards.
  license_url: https://creativecommons.org/licenses/by/3.0/
  category: Development
---

<!--
Copyright (c) 2026 John Buhay
This work is licensed under the Creative Commons Attribution 3.0 Unported License.
To view a copy of this license, visit https://creativecommons.org/licenses/by/3.0/
-->

# Google HTML/CSS style

Rules from the [Google HTML/CSS Style Guide](https://google.github.io/styleguide/htmlcssguide.html),
plus the current standards, accessibility and tooling it does not cover. The two are kept apart so
that a review can say which is which. The guide applies to source files (HTML, CSS, Sass, GSS);
minified or compiled output is exempt.

## Which rule wins

1. The project's own conventions, and the style already in a file you are editing.
2. This guide.
3. Consistency where the guide is silent.

## Core rules

**Both**

- HTTPS for images, media, style sheets and scripts, unless not available over HTTPS. No
  protocol-relative `//` URLs.
- 2 spaces, no tabs. Lowercase code (strings and CDATA such as `alt` text excepted). No trailing
  whitespace.
- UTF-8 without BOM; `<meta charset="utf-8">` in HTML; no encoding declaration in style sheets.
- Temporary or imperfect code gets `TODO(context-link-or-bug): explanation`.
- Optional: comment to explain what code covers and why.

**HTML**

- `<!doctype html>`; valid HTML where possible; each element used for its purpose.
- Alternative content for images, video, audio and `canvas`; `alt=""` if redundant, or
  decorative and not readily done in CSS.
- Structure, presentation and behaviour in separate files, with as few linked as possible.
- No entity references, except for characters special in HTML (such as `<`, `&`) and control or
  invisible characters.
- No `type` on style sheets or classic scripts. `type="module"` is required for modules.
- Avoid unnecessary `id`s: `class` for styling, `data-*` for scripting. A required `id` has a
  hyphen.
- Block, list and table elements each on their own line, children indented. Double quotes.
- Optional: omit optional tags (all of them, not some); wrap long lines.

**CSS**

- Valid CSS unless a validator bug or proprietary syntax forces otherwise.
- Class names say purpose, or are generic; short but clear; words joined by hyphens.
- Avoid ID selectors, type-qualified classes (`div.error`, unless necessary, as with helper
  classes), `!important`, user agent detection and hacks.
- Shorthand properties; `0` without unit unless required; `0.8` not `.8`; `#ebc` not `#eebbcc`.
- One selector and one declaration per line, each declaration ending in `;`; `selector {`,
  `property: value`; blank line between rules; block content indented.
- Single quotes in selectors and values (`@charset` takes double); none inside `url()`.
- Sort declarations consistently (alphabetical is the optional default).
- Optional: application prefix on class names in large or embedded code; section comments.

## How to work

**Writing:** follow the core rules. Omitting optional tags is optional: with no project convention,
say which you chose. Either way give the page a `lang` (WCAG 3.1.1), which needs
`<html lang="…">`.

**Reviewing:** report breakage and accessibility failures first, then guide departures, then
preferences. For each, give the line, the rule or what breaks, and the fix. Label anything from
`modern-practice.md` or `tooling.md` as not from the guide.

**Editing:** match the file's style. Do not reformat lines you have no other reason to change. Do
not rename classes or `id`s without searching HTML, CSS, scripts and tests for their users.

**Finishing:** run the project's validator, linter and formatter check, and view the page if you
can. Say which of these you could not run.

## References

| File | Read it when |
|---|---|
| [references/style-rules.md](references/style-rules.md) | You need the exact rule: the whole guide, with examples |
| [references/modern-practice.md](references/modern-practice.md) | Accessibility, newer HTML and CSS, or copying an example from the guide |
| [references/tooling.md](references/tooling.md) | Setting up Prettier, Stylelint, HTML validators, pre-commit or CI |
| [assets/](assets/) | Adding config: `.editorconfig`, `.prettierrc.json`, `.stylelintrc.json`, `.htmlvalidate.json` |

## Source and license

Adapted from the Google HTML/CSS Style Guide, © Google, licensed
[CC BY 3.0](https://creativecommons.org/licenses/by/3.0/); its code samples are licensed
[Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Rules are restated and condensed,
examples are shortened or rewritten, and material not in the guide is added in
`modern-practice.md`, `tooling.md` and `assets/`. Google does not endorse this skill. Guide text as
of 2026-12-24 (last source change 2026-11-06).

_Created using Anthropic Claude._
