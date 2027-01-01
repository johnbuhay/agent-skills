# Modern practice

**Nothing in this file is a rule from the Google guide.** It covers what the guide leaves out, gets
wrong or has been overtaken on, as of 2026-12-24. "Baseline widely available" and "newly available"
are the web platform's cross-browser support levels, checked at
[webstatus.dev](https://webstatus.dev); compare them with the project's browser targets.

## Errors and dated advice in the guide

| Guide | Problem | Do instead |
|---|---|---|
| Entity example uses `&eur;` | Not a named reference; it is `&euro;` | Write `€` |
| Examples (`<title>`, then content) have no `lang` | Fails WCAG 3.1.1; the HTML standard encourages `lang` | `<html lang="en">`; a start tag with attributes cannot be omitted |
| Several "recommended" documents have no `<meta charset="utf-8">` | Contradicts the Encoding rule | Include it, within the first 1024 bytes |
| Protocol example loads jQuery 3.4.0 | Old, with XSS flaws fixed in 3.5.0; 4.1.0 is current | Use a maintained version; pin it and add `integrity` for third-party files |
| `flex: 1 1 0px` "needed in IE11" | IE11 is retired | `flex: 1 1 0` is fine; `flex: 0px` still differs from `flex: 0` |
| Ordering example has `-moz-`/`-webkit-border-radius` | Prefixes long unneeded | `border-radius` alone; let a build tool add any prefix |
| `@media screen, projection` | `projection` is a deprecated media type | `@media screen`, or no query |
| `<center>` in the `TODO` example | Obsolete element | CSS |
| Type selectors justified by performance, via a 2009 article | Dated reason | Keep the rule for low specificity and reuse |
| `@charset` takes double quotes | CSS Syntax says it is not a real at-rule: only the exact bytes `@charset "…";` at the start are recognised | Leave it out and serve UTF-8 |

"Lowercase everything" also needs care: class names, `id`s, custom properties, URL paths and many
values are case-sensitive, so changing case can break a page. Inline SVG has camel-case names such
as `viewBox`. Do not lowercase human-readable text.

`0` needs a unit for times (`0s`) and inside `calc()`; these are the guide's "unless required".

## HTML today

- The HTML standard is a living standard; "HTML5" is not a version to target.
- A trailing `/` on a void element (`<br />`) has no effect, and straight after an unquoted value it
  becomes part of the value. The guide is silent; Prettier adds it.
- Omitting tags is valid but the rules are exact: a `p` closes only before certain elements, and
  tools or templates may insert content where you do not expect. Many teams and linters require
  end tags. That is a project convention, which outranks the guide.
- `id` with a hyphen avoids a JavaScript variable name, not the `window['a-b']` property. The
  standard advises against relying on that access at all; use `getElementById`.
- Prefer native elements to scripted `div`s: `button`, `dialog`, `details`, `popover` (newly
  available), `inert`. A link navigates; a `button` acts.
- `<meta name="viewport" content="width=device-width, initial-scale=1">`; never block zoom.
- Scripts: `type="module"` or `defer`. Images: `width` and `height` to avoid layout shift,
  `loading="lazy"` below the fold.
- `importmap`, `speculationrules` and JSON data blocks need their `type`.

## CSS today

| Feature | Status | Bearing on the guide |
|---|---|---|
| Nesting | widely available | Indent as block content. Unlike Sass, `&-title` cannot build a class name; write `.card-title`. Keep nesting shallow |
| `@layer` | widely available | The main alternative to `!important` and specificity contests. Note `!important` reverses layer order |
| `:where()`, `:is()` | widely available | `:where()` adds no specificity, so defaults stay easy to override |
| `:has()`, container queries, subgrid | widely available | Replace many helper classes and scripts |
| Custom properties | widely available | Name in lowercase with hyphens; case-sensitive |
| Logical properties (`margin-inline`, `inset-block`) | widely available | Prefer over left/right where text direction can change; do not mix with physical ones in a rule |
| `oklch()`, `light-dark()` | widely available | 3-digit hex applies only to hex colours |
| Range media queries (`width >= 40rem`) | widely available | |
| `@scope` | newly available (2026) | Can replace some naming prefixes |

Shorthands reset every longhand they cover: `background: red` also clears an earlier
`background-image`, and `font:` resets `line-height`. Use a longhand when changing one value of an
inherited or cascaded style. This is a real exception to "shorthand whenever possible".

## Accessibility (WCAG 2.2)

[WCAG 2.2](https://www.w3.org/TR/WCAG22/) is the current Recommendation; level AA is the usual
target. WCAG 3.0 is only a Working Draft. The guide covers semantics and alternatives but little
else. Check at least:

- `lang` on the page (3.1.1); a descriptive `<title>` (2.4.2).
- One `main`, headings in order, landmarks (1.3.1).
- Every control has a name; inputs have a `<label>` (1.3.1, 4.1.2).
- Video captions (1.2.2) are required at level A, not only "if available" as the guide says.
- Works with the keyboard alone; visible focus (`:focus-visible`), never `outline: 0` with no
  replacement (2.1.1, 2.4.7); focus not hidden by sticky bars (2.4.11).
- Contrast 4.5:1 for text, 3:1 for large text and UI parts (1.4.3, 1.4.11).
- Reflow at 320 CSS px wide and text at 200% (1.4.10, 1.4.4); use `rem` for type.
- Pointer targets at least 24 by 24 CSS px, with exceptions (2.5.8).
- A non-drag way to do anything done by dragging (2.5.7).
- Honour `prefers-reduced-motion`.
- Native HTML first; add [ARIA](https://www.w3.org/TR/wai-aria-1.2/) only for what HTML cannot say.

Automated checkers find only some failures. Test with a keyboard and a screen reader too.
