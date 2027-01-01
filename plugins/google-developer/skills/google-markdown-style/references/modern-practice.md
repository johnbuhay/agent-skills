# Modern practice

**Nothing in this file is a rule from the Google guide.** It covers what the guide leaves out,
assumes about Google's tools, or gets wrong, as of 2026-12-24. Versions were read from package
registries and release pages that day. None of the tools below was run while writing this.

## The guide assumes Google's tools

| Guide says | Outside Google |
|---|---|
| `[TOC]` | A Gitiles extension (needs `markdown.toc`; lists H1 to H3). GitHub shows the literal text and offers an Outline menu instead. Use `[TOC]` only where your renderer supports it. |
| First H1 becomes the page `<title>` | Depends on the site generator; many use front matter `title`. |
| `<a id="...">` heading targets | Gitiles documents `<a name="...">` or `{#tag}` and drops most HTML. GitHub documents `<a name="...">`. Test the form your renderer keeps. |
| Gitiles syntax links, Code Search, CL, LGTM, presubmit | Read as: your renderer's docs, repository search, pull request, approval, CI check. |
| "The auto-formatter" keeps list numbers current | Only if you run one that does; see below. |
| `<!-- mdformat off -->` (in the guide's source) | Do not assume your formatter honors it. |

## Where the guide is wrong or out of date

- **"Link titles"** means link *text*. A Markdown title is the optional `"..."` after the URL.
- **Reference-link example:** its "good" fix puts a bare URL in the sentence, which contradicts the
  advice on informative link text. Write `The [style guide](https://example.com/style) says...`.
- **Shell example:** it begins with a `$` prompt although the point is copy and paste. Leave the
  prompt out of commands to be pasted; keep output in a separate block.
- **Nested lists:** "2 spaces after the number gives a 4-space indent" holds for `1.` to `9.` only.
- **Heading capitalization:** the guide defers to sentence case, but some of its own example
  headings are in title case. Use sentence case.
- **`../` links:** GitHub supports them, treats `/` as the repository root and recommends relative
  links within a repository. The guide's preference is about maintainability; follow the project.
- **CommonMark links** point at 0.30. The current spec is
  [0.31.2](https://spec.commonmark.org/current/) (2024-01-28).

## CommonMark and GitHub Flavored Markdown

- CommonMark has no tables, task lists, footnotes, alerts or heading anchors. Those are
  extensions; check the renderer.
- A longer backtick fence (four or more) also nests a triple-backtick block; `~~~` is not the only
  way.
- In GitHub `.md` files a single newline does not break the line. In issues, pull requests and
  discussions it does, so hard-wrapping at 80 columns looks broken there. Do not wrap that text.
- GitHub docs ask for link text on a single line.
- GitHub anchors: lowercase, spaces to hyphens, punctuation removed, `-1`, `-2` for repeats.
  Gitiles builds anchors differently (case kept, parent prefixes for repeated names).

### Alerts

```markdown
> [!WARNING]
> This deletes the volume.
```

Types: `NOTE`, `TIP`, `IMPORTANT`, `WARNING`, `CAUTION`. GitHub's advice: only when crucial, one or
two per document, not consecutive, not nested in other elements. Elsewhere they may render as a
plain quote.

### Mermaid

GitHub renders fenced `mermaid` blocks in files, issues, pull requests and wikis. It keeps
diagrams reviewable as text, which the guide's image advice does not cover. Add a sentence that
says what the diagram shows. GitHub runs its own Mermaid version, which may differ from the latest
release (13.0.0), so preview new syntax. The `mermaid-diagrams` skill, if present, covers authoring.

## markdownlint

[markdownlint](https://github.com/DavidAnson/markdownlint) 0.42.2; command line
`markdownlint-cli2` 0.25.0 (Node 22 or later). Copy
[../assets/.markdownlint.jsonc](../assets/.markdownlint.jsonc) to the repository root.

```shell
markdownlint-cli2 "**/*.md" "#node_modules"
```

Add `--fix` to apply fixes; review the diff. For GitHub Actions use
`DavidAnson/markdownlint-cli2-action@v25` (v25.1.0). For pre-commit, the repository publishes a
hook at `rev: v0.25.0`. Pin actions by commit SHA if your policy requires it.

The config cannot check: explicit heading targets, informative link text beyond a few banned
phrases, reference-link placement, `../` paths, table suitability, or numbers of 10 and above
(which need one space after the marker to keep a 4-column indent).

## Formatters

Pick at most one, and check its output against the guide first. Neither matches it by default.

| Tool | Differences from the guide |
|---|---|
| Prettier 3.10.3 | Writes bullets as `- ` with one space, and emphasis as `_`. Leaves prose wrapping as it is unless `proseWrap` is set to `always` or `never`. Aligns table columns. Skip a region with `<!-- prettier-ignore-start -->` and `<!-- prettier-ignore-end -->`. |
| mdformat 1.0.0 | Writes bullets as `-`, and numbers every ordered item `1.` unless `number` is on. Tables need the `mdformat-gfm` plugin. |

With Prettier, turn off the markdownlint rules that overlap (markdownlint ships `style/prettier.json`
for this), since the list-spacing settings here would fail on its output.

## Link checking

[lychee](https://github.com/lycheeverse/lychee) 0.24.2 (`brew install lychee`):

```shell
lychee --offline --include-fragments "**/*.md"
```

`--offline` checks local links only. Drop it to check the web, on a schedule rather than on every
pull request, so that other sites' outages do not block merges. In Actions:
`lycheeverse/lychee-action@v2` (v2.9.0); set `fail: true` if a broken link should fail the job.

## Habits worth adding

- Never paste tokens, internal credentials or personal data into examples; use obvious
  placeholders.
- Say who owns a runbook and when it was last verified.
- Keep docs beside the code and change them in the same pull request.
