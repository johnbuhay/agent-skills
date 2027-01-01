# Formatting

Condensed from the Google developer documentation style guide (CC BY 4.0), reworded.

Created using Anthropic Claude.

## Contents

- Text formatting
- Italics for terms
- Headings and titles
- Heading link targets
- Lists
- Tables
- Images
- Notices
- Footnotes
- Highlights (quick overview)
- Markdown versus HTML
- HTML formatting
- Semantic tagging

## Text formatting

Bold
- Use bold (`<b>`, `**`) only for UI elements and run-in headings (including the label that starts a notice).
- In Markdown, use `**`, not `__`.

Italics (`<i>`, `_`)
- Use sparingly.
- Use for introducing or defining terms and for words used as words.
- For emphasis, use italics, never bold or underline; better, let the wording carry it. HTML: `em`. Markdown: `_` (Markdown has no semantic tagging).
- In Markdown, prefer `_` over `*` so italics are easy to tell from bold.
- Italicize titles of full-length works (books, films, web series), unless the title is part of a link.
- Italicize math variables (_x_ + _y_ = 3), not operators.
- Italicize version variables: version 1.4._x_.

Underline: reserve for link text.

Code font
- HTML `<code>`, Markdown backticks for inline code, code in text, and user input.
- Code blocks: `<pre>` or triple-backtick fences.
- Covers filenames, class and method names, HTTP status codes, console output, placeholders, and similar.

Capitalization
- American English conventions.
- Sentence case for all headings, titles, and navigation.
- All caps for placeholders.

Quotation marks
- Punctuate quotations American style.
- Titles of shorter works (articles, episodes) go in quotation marks, unless part of a link.

Fonts
- Never override global font type, size, or color, and don't modify font styles inline.
- Style through semantic HTML or Markdown (`<code>`, backticks), not manual monospace styling.

Other
- Write "and", not `&`, including in headings and navigation. Exception: a UI element or menu name that contains `&`.
- Keep quotation marks and end punctuation outside link text.

Source: https://developers.google.com/style/text-formatting

## Italics for terms

- New term defined on the spot: italicize the first mention. No bold, no quotation marks. "A _Clos network_ is a kind of multistage network."
- Word, phrase, or letter referred to as itself: italicize. No bold, no quotation marks. "Add _'s_ to form the possessive."

Source: https://developers.google.com/style/italics-terms

## Headings and titles

Wording
- Sentence case. Make headings descriptive and unique so readers can navigate.
- Title a document by its main purpose (a tutorial with a conceptual intro still gets a task title). Word each section heading by that section's content.
- Task heading: bare infinitive. "Create an instance", not "Creating an instance".
- Conceptual heading: noun phrase not starting with -ing. "Migration to Google Cloud", not "Migrating to Google Cloud".
- Section that applies only to some users or scenarios: prefix `Optional:`. "Optional: Customize your alias", not "Customize your alias (optional)".
- Mixing task and conceptual headings in one document is fine.
- Guidance for body text (for example, on contractions and articles) applies to headings too.
- Avoid starting with an -ing word ("Transfer data sets", not "Transferring data sets"). Exceptions: when there's no good alternative ("Billing", "Pricing"). An -ing word later in the heading is fine ("Introduction to BigQuery monitoring").

Style
- Keep punctuation simple; heavy punctuation signals an over-complex heading.
- Abbreviate only if the short form is the better-known one. Define it at first use in body text (in the heading only if the extra length is worth it). Prefer the more prominent term for SEO.
- No numbers to show section order; hierarchy and order do that.
- Avoid code items. If unavoidable, pair code font with a noun.
- No links in headings (they look like styling).

Hierarchy
- Exactly one `h1` per page, unique across the doc set.
- Don't repeat the page title as a section heading. Title "Create and start VM instances"; sections "Create a VM", "Start a VM".
- Use real heading levels (`h1`-`h3`, `#`-`###`); don't skip levels.
- Don't choose a level for its looks and don't invent heading styles; use CSS.
- No empty headings: put content (at least an intro sentence) between a heading and its first subheading.
- When introducing a group of H3 or lower sections, say "the following sections", not "this section" or "these sections".

Source: https://developers.google.com/style/headings

## Heading link targets

Add a custom anchor when you want one shorter than the generated one, expect heavy linking, or are rewording a heading whose anchor is auto-generated.

Anchor text: lowercase, hyphenated, descriptive, concise.

HTML, recommended:

```html
<section id="intro-to-everything"><h2>Introduction to everything</h2>...</section>
<h2><a name="intro-to-everything">Introduction to everything</a></h2>
<a name="intro-to-everything"></a>
<h2>Introduction to everything</h2>
```

Acceptable: `<h2 id="intro-to-everything">`.

Markdown (where the renderer supports attribute lists), recommended at the end of the heading line:

```markdown
## Help conserve habitat {: #conserve-habitat }
```

Acceptable: `{: id='conserve-habitat' }` or `{: id="conserve-habitat" }`.

Revising a heading
- Auto-generated anchor: add a custom anchor using the old ID (inspect the published page to find it). `## Introduction to everything {: #introduction-to-some-things }`
- Existing custom anchor: keep it, unless it contains a term you must remove (for example, a disrespectful one).
- If you change a custom anchor, update links that use it; old inbound links land on the page but not the section.

Source: https://developers.google.com/style/headings-targets

## Lists

Choosing
- List versus table: see Tables.
- No one-item lists. Exception: a single-step procedure.
- Numbered (`ol`): order matters (steps, phases, priorities). Nested sequences use lowercase letters or lowercase Roman numerals.
- Bulleted (`ul`): no order. Make clear whether all items are required.
- Description list (`dl`, `dt`, `dd`): terms with explanations.
- Bulleted list with run-in headings (`ul`): explains several concepts compactly.

Introductions
- Usually introduce with a sentence: end with a colon if the list follows immediately, a period if something (such as a note) intervenes.
- Skip the intro if the preceding heading gives enough context.
- Use a complete sentence, not a fragment the items finish. "To get the driver, follow these steps:", not "To get the driver:". "Use the Submit button for any of the following purposes:", not "Use the Submit button to:".
- "the following" can serve as a noun phrase.

Items
- Parallel grammar across items where possible.
- Multiple paragraphs in an item are fine; use `p`, not `br`.
- Sub-steps in procedures follow the procedure rules.

Numbering
- Reverse order: `<ol reversed>`.
- `value` attribute sets a number manually; usually avoid, since it breaks when items change.

Capitalization and punctuation (numbered, lettered, bulleted)
- Capitalize each item, unless case is meaningful (for example, glossary terms).
- End each item with punctuation, except when the item is: a single word, verbless, entirely code, or entirely link text or a document title.
- If that yields a mix, rewrite for parallelism or punctuate every item.

Description lists
- Don't add an explanation to just one item; convert to a description list and explain all.
- Capitalize terms (in most contexts); no period after a term.
- Generally end each description with a period.

Run-in headings
- Capitalize the heading; end it with a period or colon, consistently within the list. Bolding that punctuation is your choice.
- After a period: capitalize the description and end it with a period.
- After a colon: start lowercase; omit the period for verbless items or phrase lists, add it if there's a verb or a complete thought.
- Never use a dash to separate term and description.

```markdown
- **Purple**: a vibrant color
- **Tea**: chai latte, black tea, green tea
```

The period style, in a separate list (don't mix the two in one list):

```markdown
- **Fuel.** The airline reduces baggage weight.
```

Inline lists
- Use serial commas.
- Don't end with "etc." or "and so on"; signal incompleteness up front ("data like logs, clickstreams, and transactions").

UI text (not prose documentation) follows Material Design punctuation rules instead.

Source: https://developers.google.com/style/lists

## Tables

List or table?

| Each item is | Use |
|---|---|
| A single unit | Numbered, lettered, or bulleted list |
| A pair of related data | Description list (sometimes a table) |
| Three or more related data | Table |

Don't use tables
- For page layout (use CSS).
- For a single row, usually (exception: consistency in reference docs).
- For a single column (make it a list).
- For code snippets.
- To split a long one-dimensional list into columns; tables are for two-dimensional data.
- In the middle of a numbered procedure (avoid).

Introductions and placement
- Introduce with a complete sentence stating the purpose (not all screen readers announce tables); colon if immediately before, period if something intervenes.
- Refer to position ("the following table", "the preceding table").
- Don't put a table mid-sentence.
- Avoid footnotes; if used, place them right after the table.

Captions
- Not needed with one table, but keep it next to the text that refers to it.
- Several nearby tables: caption each, with `caption` as the first child of `table`: `<caption><b>Table 1.</b> Prehistoric birds</caption>`. Sentence case, no final period.
- Refer by number ("as shown in table 2"), lowercase "table" except at sentence start. CSS controls placement and style.
- Avoid linking to tables; refer by number.

Structure
- No styling on the `table` element. Mark headers with `th`, not color or font alone; add `scope` as appropriate.
- Headers only in the first row and first column.
- Column heads: sentence case, concise, no end punctuation (no period, ellipsis, or colon).
- No merged cells (`colspan`, `rowspan`).
- Sort rows logically, else alphabetically.
- Split long or complex tables (such as multiple header rows).
- Images or symbols that carry information need descriptive `alt`.
- Multi-paragraph cells are fine; use `p`, not `br`.
- Use responsive table CSS where possible.

Source: https://developers.google.com/style/tables

## Images

When and what
- Use only for visuals that words convey poorly. Screenshot only UI that matters to the discussion.
- Never image text, code, or terminal output; use real text.
- Don't introduce new information only in an image.

Creating files
- Diagrams: SVG preferred, else PNG unless there's a good reason. No transparent background.
- Animation or video: MP4 or similar, never animated GIF.
- Screenshots: same OS and same look (such as drop shadows) across a document or set.
- Crop to the relevant part (also ages better).
- No PII. Cover it with a 100% opaque solid overlay; blur and mosaic can be reversed. Flatten layered formats (PDF, TIFF) on export.
- No image maps (accessibility, browser and mobile problems, upkeep); list text references after the image.
- Use descriptive filenames.

Introductions
- Introduce most images with a complete sentence (colon if immediately before, period if something intervenes). Exception: screenshots right after procedure text describing that UI.

Alt text
- Always include the `alt` attribute on `img`; without it, screen readers may read the filename.
- Decorative or redundant images (screenshot illustrating form fields, UI icons, eye candy, info already in text): `alt=""`.
- Test: swapping images for their alt text shouldn't change the page's meaning.
- Write for the context, not just the content. Short and descriptive, 155 characters or fewer; if more is needed, summarize in `alt` and describe in body text.
- Full sentence or noun phrase, with punctuation.
- No "Image of" or "Photo of".
- Same alt text for repeated instances (icons, controls, status indicators).
- Avoid all caps (may be spelled out).
- Introduce diagrams in the text, not in alt; a caption doesn't replace alt.

Captions (optional)
- Concise summary; complete sentences recommended; always end punctuation. "Bounded contexts" is too thin.
- Numbering is optional: `<b>Figure 1.</b> Description.`
- HTML: wrap `img` and `figcaption` in `figure`.

Referring to figures
- No spatial references ("the image above").
- With numbers, always cite by number: "as shown in figure 1" (lowercase except at sentence start).
- Without numbers, show the figure again where needed.
- Don't quote the caption in the referring sentence.

Figure descriptions
- Body text giving the same information as the figure, punctuated; use when the caption isn't enough.

Text inside figures
- Mostly avoid embedded text in screenshots (accessibility, search, localization); if used, repeat the information in accessible text.
- Keep it brief; avoid full sentences and punctuation; sentence case.
- No embedded captions or descriptions, and no new abbreviations.
- Numbered callouts help tie to a description; don't use callouts for detailed annotation.
- Use full trademarked product names.

High resolution
- Add `srcset` and keep `src` (the fallback):

```html
<img src="board.png" srcset="board.png 1x, board_2x.png 2x" width="375" alt="">
```

- `width` is the CSS pixel size; don't set height.
- `src` points to the 1x image even if your original is 2x.
- List every resolution in `srcset` (supporting browsers ignore `src`); `3x`, `4x` are possible.
- 2x is exactly double (within a pixel). Suggested name: `BASENAME_2x.EXT`.
- Never upscale 1x to make 2x; only downscale. With only 1x, use it alone.
- Frequently revised image: it's fine to use the 2x file for both until it stabilizes.

Layout
- Use site CSS for placement; no inline `style` alignment or margins.
- Don't make images too small (full width is fine), and generally no wider than the column (for example, 856px, or 1712px for 2x). Resize full-resolution screenshots; ask designers for correctly sized pairs.
- Consider printing.
- Don't center images, don't put `img` inside `p`, and don't link to a figure on the same page unless the page is very long and the link is far away.

Source: https://developers.google.com/style/images

## Notices

- Readers may skip notices. Write it as normal text first, then decide whether it needs a notice.
- Use few; avoid two or more in a row or nested, and reorganize instead.

| Type | Use for |
|---|---|
| Note | Useful, non-critical aside or tip |
| Caution | Proceed carefully |
| Warning | Don't do this, or irreversible: risk of lost data, money, work, or security |
| Success | Successful or error-free state; interactive or dynamic content only |

Use a note only if all are true: it's relevant but skippable without failure; the interruption doesn't derail the reader (no alternate path); and it isn't a continuation, result, or pointer within the flow.

Don't use a note for
- Cross-references.
- Prerequisites or earlier steps (put them before the step).
- A full procedure step.
- Information needed to succeed.
- In-flow content such as expected results.

Use your site's notice style. Without one in HTML: `<aside class="note"><b>Note:</b> Text.</aside>`.

Source: https://developers.google.com/style/notices

## Footnotes

- Avoid them: poor accessibility and hard to localize.
- Instead use a cross-reference, a note, or a parenthetical.
- If there's no other way, use a superscript number (`<sup>1</sup>`) and put the footnote at the bottom of the page.

Source: https://developers.google.com/style/footnotes

## Highlights (quick overview)

Tone and content
- Conversational and friendly, not frivolous.
- Don't pre-announce.
- Descriptive link text.
- Write accessibly and for a global audience.

Language
- Second person ("you", not "we").
- Active voice; make the actor clear.
- American spelling and punctuation.
- Conditions before instructions.
- Check the word list for specific terms.

Formatting and organization
- Sentence case for titles and headings.
- Numbered lists for sequences, bulleted for most others, description lists for paired data.
- Serial commas.
- Code font for code, bold for UI elements.
- Unambiguous dates.

Images
- Provide alt text; use high-resolution or vector images when practical.

Source: https://developers.google.com/style/highlights

## Markdown versus HTML

- Either is fine; follow what your team or template already uses.
- Markdown is easier to write and read as source.
- HTML is more expressive (semantic tagging, some effects, such as nonbreaking spaces inside `code`). Some guide rules naming HTML elements may not apply to Markdown.

Source: https://developers.google.com/style/markdown

## HTML formatting

Follow the Google HTML/CSS Style Guide, except: don't omit optional elements.

Applies to HTML and generally to other doc sources (YAML, Markdown):
- Indent with spaces, never tabs; two per level.
- Lowercase elements and attributes.
- No trailing spaces (unless Markdown needs them).

Line length: break at 80 characters. Exceptions:
- `meta` information at the top of a file stays on one line.
- Don't break URLs. Put a long URL on its own line with its `href`:

```html
<a href="https://example.com/very-long-url.html"
>link text</a>
```

In `<pre>` code blocks, also wrap at 80, but:
- In a file with a different consistent width, match it for small edits rather than reflowing.
- Never change the code's meaning when wrapping; ask someone who knows the language. Sometimes a long line is unavoidable.

Source: https://developers.google.com/style/html-formatting

## Semantic tagging

- Use HTML elements for their intended purpose (for example, `cite` for titles of standalone works; see MDN on semantics).
- If no semantic element fits, use CSS or a purely visual element; never borrow an element with a different meaning for its look.
- No frames or tables for layout; use CSS.
- Headings only for real hierarchy, not visual style.
- `em` means emphasis; use `i` for non-emphatic italics.
- `strong` means strong importance; use `b` for bold without that meaning.
- `br` only for line breaks that are part of the content (poems, addresses). For spacing use `p` and CSS.

Source: https://developers.google.com/style/semantic-tagging
