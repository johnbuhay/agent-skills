# Style rules

The [Google HTML/CSS Style Guide](https://google.github.io/styleguide/htmlcssguide.html), section
by section. Examples are shortened or rewritten. Where the guide is wrong, incomplete or dated, the
note is in [modern-practice.md](modern-practice.md).

## Contents

Background · General · HTML style · HTML formatting · CSS style · CSS formatting · CSS meta ·
Consistency

## Background

The goals are collaboration, code quality and support for tooling. The rules apply to raw working
files using HTML and CSS, including Sass and GSS. Tools may obfuscate, minify and compile as long
as general code quality is kept.

## General

### Protocol

Use HTTPS for embedded resources where possible: always `https:` for images and other media, style
sheets and scripts, unless the file is not available over HTTPS. Neither `http:` nor
protocol-relative URLs.

```html
<!-- Not recommended -->
<script src="//example.com/app.js"></script>
<script src="http://example.com/app.js"></script>
<!-- Recommended -->
<script src="https://example.com/app.js"></script>
```

```css
@import 'https://fonts.googleapis.com/css?family=Open+Sans';
```

### Indentation

2 spaces at a time. No tabs, and no mix of tabs and spaces.

### Capitalization

Only lowercase: element names, attributes, attribute values (unless `text/CDATA`), selectors,
properties and property values (except strings).

```html
<A HREF="/">Home</A>                      <!-- Not recommended -->
<img src="google.png" alt="Google">       <!-- Recommended -->
```

```css
color: #E5E5E5;   /* Not recommended */
color: #e5e5e5;   /* Recommended */
```

### Trailing whitespace

Remove it. It is unnecessary and complicates diffs.

### Encoding

UTF-8 without a byte order mark; set the editor to match. Declare it in HTML templates and
documents with `<meta charset="utf-8">`. Do not declare it in style sheets, which are assumed to be
UTF-8. See W3C's
[character encoding tutorial](https://www.w3.org/International/tutorials/tutorial-char-enc/).

### Comments

Explain code as needed, where possible: what it covers, its purpose, why this solution. This item
is optional, since fully documented HTML and CSS is not a realistic demand; it depends on the
project's complexity.

### Action items

Use `TODO` comments for code that is temporary, a short-term solution, or good enough but not
perfect. Format: `TODO` in capitals, a link to the context in parentheses (a bug reference is
preferred, since bugs are tracked), a colon, an explanation. The fixed format makes them
searchable.

```django
{# TODO(b/12345): Revisit centering. #}
```

## HTML style

### Document type

Use `<!doctype html>` at the start of the document, for no-quirks mode. No doctype gives quirks
mode, and other doctypes may give limited-quirks mode, both of which cause subtle incompatibilities.

### Validity

Use valid HTML where possible. The exception is a performance goal on file size that cannot
otherwise be met. Test with a tool such as the [Nu HTML checker](https://validator.w3.org/nu/).

```html
<!-- Not recommended: no doctype or charset, article not closed -->
<title>Test</title>
<article>This is only a test.
<!-- Recommended -->
<!doctype html>
<meta charset="utf-8">
<title>Test</title>
<article>This is only a test.</article>
```

### Semantics

Use elements (not "tags") for what they were created for: headings for headings, `p` for
paragraphs, `a` for anchors. It matters for accessibility, reuse and code efficiency.

```html
<div onclick="goToRecommendations();">All recommendations</div>  <!-- Not recommended -->
<a href="recommendations/">All recommendations</a>               <!-- Recommended -->
```

### Multimedia fallback

Offer alternative access to multimedia such as images, video and `canvas` animation: meaningful
`alt` text for images, transcripts and captions for video and audio if available. Use `alt=""` for
an image whose text would be redundant, or that is purely decorative and cannot immediately be done
in CSS.

```html
<img src="spreadsheet.png">                                <!-- Not recommended -->
<img src="spreadsheet.png" alt="Spreadsheet screenshot."> <!-- Recommended -->
```

### Separation of concerns

Strictly keep structure (markup), presentation (style) and behaviour (script) apart, with as little
interaction between them as possible. Documents and templates hold only structural HTML. Link as
few style sheets and scripts as possible. Changing documents and templates always costs more than
changing style sheets and scripts.

```html
<!-- Not recommended -->
<link rel="stylesheet" href="base.css" media="screen">
<link rel="stylesheet" href="grid.css" media="screen">
<h1 style="font-size: 1em;">Title</h1>
<center><u>Text</u></center>
<!-- Recommended -->
<link rel="stylesheet" href="default.css">
<h1>Title</h1>
<p>Text
```

### Entity references

Do not use them (`&mdash;`, `&rdquo;`, `&#x263a;`) when files, editors and teams all use UTF-8:
write the character. Exceptions: characters with a special meaning in HTML (`<`, `&`) and control
or invisible characters (such as a no-break space).

### Optional tags

Optional rule: consider omitting optional tags, for file size and scannability. The
[HTML standard](https://html.spec.whatwg.org/multipage/syntax.html#syntax-tag-omission) lists
which may be omitted. The guide says this may need a grace period, and that it is best to omit all
optional tags, not a selection.

```html
<!-- Not recommended -->
<!doctype html>
<html>
  <head>
    <title>Spending money, spending bytes</title>
  </head>
  <body>
    <p>Sic.</p>
  </body>
</html>
<!-- Recommended -->
<!doctype html>
<title>Saving money, saving bytes</title>
<p>Qed.
```

### `type` attributes

Omit `type` on style sheets (unless not CSS) and scripts (unless not JavaScript). HTML implies
`text/css` and `text/javascript`, safely even in older browsers. JavaScript modules must use
`type="module"`.

```html
<link rel="stylesheet" href="https://example.com/main.css">
<script src="https://example.com/app.js"></script>
<script src="https://example.com/module.js" type="module"></script>
```

### `id` attributes

Avoid unnecessary `id`s. Prefer `class` for styling and `data-*` attributes for scripting. Where an
`id` is strictly required, always put a hyphen in it (`user-profile`, not `profile` or
`userProfile`) so it cannot be written as a JavaScript identifier: browsers expose `id`s as named
properties on `window`, which can cause unexpected behaviour.

```html
<div id="userProfile"></div>                 <!-- Not recommended -->
<div aria-describedby="user-profile">        <!-- Recommended: id is required -->
  <div id="user-profile"></div>
</div>
```

## HTML formatting

### General formatting

Put every block, list or table element on a new line, whatever its CSS `display`, and indent it if
it is a child of a block, list or table element. If whitespace between list items causes trouble,
all `li` elements may go on one line; a linter should warn rather than fail.

```html
<blockquote>
  <p><em>Space</em>, the final frontier.</p>
</blockquote>
<table>
  <thead>
    <tr>
      <th scope="col">Income
      <th scope="col">Taxes
  <tbody>
    <tr>
      <td>$ 5.00
      <td>$ 4.50
</table>
```

### Line wrapping

Optional: there is no column limit, but wrap long lines if that significantly improves
readability. Indent continuation lines so wrapped attributes are distinct from child elements. Wrap
consistently within a project, ideally enforced by a formatter. All of these are acceptable:

```html
<button
  mat-icon-button
  class="menu-button"
>
  <mat-icon>menu</mat-icon>
</button>

<button mat-icon-button class="menu-button"
    (click)="openMenu()">
  <mat-icon>menu</mat-icon>
</button>

<button
    mat-icon-button
    class="menu-button">
  <mat-icon>menu</mat-icon>
</button>

<button mat-icon-button
        class="menu-button">
  <mat-icon>menu</mat-icon>
</button>
```

### Quotation marks

When quoting attribute values, use double quotes.

```html
<a class='button'>Sign in</a>   <!-- Not recommended -->
<a class="button">Sign in</a>   <!-- Recommended -->
```

## CSS style

### Validity

Use valid CSS where possible, unless dealing with validator bugs or needing proprietary syntax.
Test with a tool such as the [W3C CSS validator](https://jigsaw.w3.org/css-validator/). Validation
finds CSS that has no effect and can be removed.

### Class naming

Use meaningful or generic names, not presentational or cryptic ones. Prefer specific names that
reflect purpose: they are easiest to understand and least likely to change. Generic names are a
fallback for "helper" elements with no particular meaning. Either kind avoids needless changes to
documents and templates.

```css
.yee-1901 {}                        /* Not recommended: meaningless */
.button-green {}                    /* Not recommended: presentational */
.clear {}                           /* Not recommended: presentational */
.gallery {} .login {} .video {}     /* Recommended: specific */
.aux {} .alt {}                     /* Recommended: generic */
```

### Class name style

As short as possible but as long as necessary: `.nav` and `.author`, not `.navigation` and `.atr`.

### Class name delimiters

Separate words and abbreviations with hyphens, and nothing else.

```css
.demoimage {}     /* Not recommended */
.error_status {}  /* Not recommended */
.video-id {}      /* Recommended */
.ads-sample {}    /* Recommended */
```

### Prefixes

Optional. In large projects, and in code embedded in other projects or external sites, prefix class
names with a short, unique, application-specific namespace and a hyphen (`.adw-help`,
`.maia-note`). It prevents name clashes and helps search and replace.

### Type selectors

Avoid qualifying class names with element names unless necessary (for example with helper classes):
`.error`, not `div.error`. The guide gives performance as the reason for avoiding unneeded
ancestor selectors.

### ID selectors

Avoid them. An `id` must be unique on a page, which is hard to guarantee across many components and
engineers. Prefer class selectors in all situations.

### Shorthand properties

Use shorthand properties (such as `font`) whenever possible, even when setting only one value.

```css
/* Not recommended */
border-top-style: none;
font-family: palatino, georgia, serif;
font-size: 100%;
line-height: 1.6;
padding-bottom: 2em;
padding-left: 1em;
padding-right: 1em;
padding-top: 0;
/* Recommended */
border-top: 0;
font: 100%/1.6 palatino, georgia, serif;
padding: 0 1em 2em;
```

### 0 and units

No unit after `0` unless required.

```css
flex: 0px;      /* this flex-basis component requires a unit */
flex: 1 1 0px;  /* not ambiguous without it, but IE11 needed it */
margin: 0;
padding: 0;
```

### Leading zeros

Always include them for values between -1 and 1: `font-size: 0.8em;`.

### Hexadecimal notation

Use 3-character hex colours where the colour permits: `#ebc`, not `#eebbcc`.

### `!important`

Avoid it. It breaks the natural cascade and makes styles hard to reason about and compose. Override
with [selector specificity](https://developer.mozilla.org/en-US/docs/Web/CSS/Specificity) instead.

### Hacks

Avoid user agent detection and CSS hacks: try another approach first. Both are a last resort.
Allowing them freely leads projects to use them far too often.

## CSS formatting

### Declaration order

Sort declarations consistently within a project. Alphabetical order is optional, suggested where no
tooling enforces another order. Ignore vendor prefixes when sorting, but keep several prefixes of
one property sorted (`-moz` before `-webkit`).

```css
background: fuchsia;
border: 1px solid;
-moz-border-radius: 4px;
-webkit-border-radius: 4px;
border-radius: 4px;
color: black;
```

### Block content indentation

Indent all block content, including rules within rules.

```css
@media screen, projection {

  html {
    background: #fff;
    color: #444;
  }

}
```

### Declaration stops

A semicolon after every declaration, including the last.

### Property name stops

`property: value`: one space after the colon, none before it.

### Declaration block separation

One space between the last selector and `{`, with the brace on the selector's line.

```css
.video{ }    /* Not recommended */
.video
{ }          /* Not recommended */
.video { }   /* Recommended placement */
```

### Selector and declaration separation

Each selector and each declaration starts on a new line.

```css
/* Not recommended */
a:focus, a:active {
  position: relative; top: 1px;
}
/* Recommended */
h1,
h2,
h3 {
  font-weight: normal;
  line-height: 1.2;
}
```

### Rule separation

A blank line between rules.

### Quotation marks

Single quotes for attribute selectors and property values. No quotes in `url()`. Exception:
`@charset`, if needed, takes double quotes.

```css
@import url("https://example.com/a.css");     /* Not recommended */
@import url(https://example.com/a.css);       /* Recommended */

html {
  font-family: 'open sans', arial, sans-serif;
}
```

## CSS meta

### Section comments

Optional: where possible, group style sheet sections with a comment, separated by new lines.

```css
/* Header */

.adw-header {}

/* Footer */

.adw-footer {}
```

## Consistency

The guide closes with "be consistent". When editing, look at the surrounding code and follow its
style. The global rules give a shared vocabulary, but local style matters too: added code that
looks very different from its surroundings disrupts the reader.
