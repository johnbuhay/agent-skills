# Style rules

The [Google Markdown style guide](https://google.github.io/styleguide/docguide/style.html),
section by section, restated. Where the guide assumes Google's internal tools or is wrong, the
note is in [modern-practice.md](modern-practice.md).

## Contents

Goals and process · Capitalization · Document layout · Table of contents · Line length ·
Trailing whitespace · Headings · Lists · Code · Links · Images · Iframes · Tables · HTML ·
Sentence order

## Goals and process

Keep Markdown simple and, wherever possible, consistent with the whole corpus. Balance three goals:
readable and portable source; a corpus maintainable over time and across teams; simple, memorable syntax.

### Minimum viable documentation

- A small set of fresh, accurate documents is better than a sprawl in disrepair.
- Own your docs and keep them current, as you would tests.
- Identify what is really needed (release docs, API docs, testing guidelines).
- Delete cruft often, in small batches.

### Better is better than best

Documentation review is held to a different standard from code review. Reviewers should ask for
improvements, but in general the author can always invoke the "Better/Best Rule". Set a lower bar
for each change so that more changes happen.

As a reviewer:

1.  When reasonable, approve immediately and trust that comments will be fixed.
2.  Prefer suggesting an alternative to leaving a vague comment.
3.  For substantial changes, start your own follow-up change. Avoid "you should *also*..."
    comments especially.
4.  On rare occasions, hold a change that makes the docs worse. Asking for a revert is acceptable.

As an author:

1.  Do not waste cycles on trivial argument; concede early and move on.
2.  Cite the Better/Best Rule as often as needed.

## Capitalization

Keep the original capitalization of product, tool and binary names: `# gShoe style guide` and
`gShoe`, not `GShoe`.

For titles and headings, follow the
[Google developer documentation capitalization guidance](https://developers.google.com/style/capitalization#capitalization-in-titles-and-headings).

## Document layout

Documents generally benefit from some variation of:

```markdown
# Document title

Short introduction.

[TOC]

## Topic

Content.

## See also

* https://example.com/more_info
```

- **Title:** the first heading is level one, ideally the same or nearly the same as the filename.
  The first H1 is used as the page `<title>`.
- **Author:** optional, under the title. Revision history generally suffices.
- **Introduction:** 1 to 3 sentences of overview, written for a complete newcomer: what is this,
  and why would I use or extend it?
- **Topics:** all further headings start at level 2.
- **See also:** miscellaneous links at the bottom.

## Table of contents

- Use a `[TOC]` directive unless all the content is visible without scrolling on a laptop.
- Only use it if the hosting supports it (Gitiles does).
- Put it after the introduction and before the first H2. It inserts the contents where it is
  written, so placement matters for screen readers and keyboard users: at the bottom of the file it
  would be read last.

## Line length

Wrap at 80 characters, as code does: tools built for code work better (some do not soft wrap), and
editing habits and review carry over.

Exceptions:

- Links, with any punctuation that belongs to them. Text before and after the link still wraps.
- Tables (but see [Tables](#tables) for keeping them short).
- Headings.
- Code blocks.

```markdown
*   See the
    [foo docs](https://gerrit.googlesource.com/gitiles/+/HEAD/Documentation/markdown.md)
    and find the logfile.
```

## Trailing whitespace

Do not use it. CommonMark turns two trailing spaces into `<br />`, but many directories have a
presubmit check for trailing whitespace and many IDEs strip it. Use a trailing backslash, sparingly:

```markdown
For some reason I just really want a break here,\
though it's probably not necessary.
```

Best is to need no `<br />` at all: a blank line makes a new paragraph.

## Headings

### ATX style

Use `# Heading 1`, `## Heading 2`. Not `=` or `-` underlines, which are harder to maintain and
leave editors guessing the level.

### Unique, complete names

Name every heading, sub-sections included, uniquely and descriptively, because anchors are built
from headings. Prefer `### Foo summary` and `### Bar summary` to two `### Summary`.

### Spacing

Prefer a space after `#` and a blank line before and after. Not `##Heading 2` with text directly
below.

### Explicit targets

Always give headings explicit targets, even where one matches the automatic anchor, so that other
people's deep links survive a heading edit. It also gives readable URLs for long or punctuated
headings.

```markdown
<a id="short-subtopic"></a>

### Sub-topic with a very long name - one that makes an ugly target, maybe?
```

### Single H1

Use one H1, the document title; everything else is H2 or deeper. Some themes hide later H1s.

## Lists

### Numbering

Number ordered lists fully (`1.`, `2.`, `3.`), including long ones; it reads better in source. The
older advice to repeat `1.` no longer applies, because the formatter keeps numbers current.

### Indentation

Use a 4-space indent for nesting and wrapped text, in numbered and bulleted lists:

```markdown
1.  Two spaces after the number, so text is indented 4 spaces.
    Wrapped text is indented 4 spaces.
2.  Two spaces again.

*   Three spaces after a bullet, so text is indented 4 spaces.
    Wrapped text is indented 4 spaces.
    1.  Nested numbered item, 2 spaces after the number.
        Wrapped text in a nested list is indented 8 spaces.
*   Back to the outer list.
```

The same applies without nesting. One space after the marker, unindented wrapped text and
irregular nesting may render but are messy.

## Code

Code formatting does two things, usually together: renders text literally and tells the reader it
is code. Use it whenever text must be entered exactly: code and command snippets, file names, fake
example paths and URLs.

### Inline

- Backticks for short quotations, commands, field names: ``run `really_cool_script.sh arg` ``.
- Use it for file types in a generic sense too: "update your `README.md`".
- Use a code span to stop processing, such as a fake path or example URL that would autolink:
  `` `https://www.google.com/search?q=$TERM` ``.

### Code blocks

- Use a fenced block for anything longer than a line.
- Only when the content itself contains three backticks, enclose it in `~~~`.
- Best practice: declare the language.
- Strongly recommended: fences, not 4-space indented blocks, which cannot name a language, have
  unclear boundaries and are harder to search for.
- Command-line snippets are meant to be pasted, so escape newlines with a single trailing `\`:

````markdown
```shell
$ some command --flag --foo=longlonglonglonglongvalue \
  --bar=anotherlonglonglonglonglonglonglonglonglonglongvalue
```
````

### Code blocks in lists

Indent the block so that it does not break the list:

````markdown
*   Bullet.

    ```c++
    int foo;
    ```

*   Next bullet.
````

Indenting 4 spaces beyond the list indentation (8 here) also makes a code block, though fences are
preferred.

## Links

Long links hurt readability and break wrapping. Shorten links wherever possible.

### Paths

- Relative paths are fairly safe within the same directory: `[...](other-page.md)`.
- For other directories use an explicit path: `[...](/path/to/another/dir/other-page.md)`.
- Avoid relative paths that climb with `../`.

### Informative link text

Readers scan, and links catch the eye. Do not use "here", "link" or the URL as the text. Write the
sentence naturally, then wrap the most fitting phrase:

```markdown
See the [Markdown guide](markdown.md) for more info, or check out a
[typical test result](https://example.com/logs/aba28c38).
```

### Unnecessary parameters

Delete URL parameters that are not needed to reach the page, such as those left over from a search
or a `user=` value.

### Reference links

Reference links hide the destination in source and add syntax, so use them with care.

- **Long links:** use one when the inline URL would hurt the readability of the text. Not for
  short URLs.
- **Tables:** use them more often, since cells cannot wrap.
- **Duplication:** consider them when one destination is used several times.
- **Placement:** the guide recommends defining them just before the next heading, at the end of the section of first use
  (a section is the text between two headings), like footnotes on a page. Exception: definitions
  used in several sections go at the end of the document. If your editor or formatter places them
  elsewhere, let it.

```markdown
The [style guide] says not to use reference links unless you have to.

[style guide]: https://docs.google.com/document/d/13HQBxfhCwx8lVRuN2Wf6poqvAfVeEXmFVcawP5I6B3c/edit

## Next section
```

## Images

- Use them sparingly and prefer simple screenshots; plain text gets to the point faster.
- Use one when showing is easier than describing, such as navigating a UI.
- Always describe the image in text for readers who cannot see it.

## Iframes

Do not self-close `<iframe>`. It is not a void element like `<img>`, so `<iframe src="..." />`
stays open and swallows what follows. Write `<iframe src="..."></iframe>`.

## Tables

Use a table for tabular data that needs to be scanned quickly. Avoid one when a list would do;
lists are much easier to write and read.

Signs of a bad table:

- Poor distribution: columns that do not differ across rows, or empty cells.
- Unbalanced dimensions: very few rows for many columns, or the reverse.
- Rambling prose in cells; a table should be succinct.

Subheadings and lists can sometimes present the same information better.

A table is the best choice with fairly uniform data across two dimensions and many parallel items
with distinct attributes. Keep it compact with reference links:

```markdown
Transport | Favored by     | Advantages
--------- | -------------- | ----------------------------
Swallow   | Coconuts       | [Fast when unladen][airspeed]
Bicycle   | Miss Gulch     | [Weatherproof][proofing]

[airspeed]: https://example.com/airspeed
[proofing]: https://example.com/kansas/
```

## HTML

Strongly prefer standard Markdown. If something seems impossible, ask whether you need it; apart
from big tables, Markdown covers almost everything. HTML reduces readability and portability,
including for tools that show source or render it differently.

## Sentence order

Arrange clauses for skimming. These orders are often easier to read:

| Prefer | Over | Why |
|---|---|---|
| If you have case A, do B. | Do B if you have case A. | Others can skip B |
| Do C because of D. | D, therefore do C. | Readers already doing C can skip D |
