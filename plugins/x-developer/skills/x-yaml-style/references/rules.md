# YAML rules

## Implicit types

YAML 1.1 and 1.2 disagree, and tools do not all say which they follow.

| Written | 1.2 core schema | 1.1-style parser |
|---|---|---|
| `no`, `on` | string | boolean |
| `010` | integer 10 | octal 8 |
| `22:30` | string | base-60 integer 1350 |
| `1.20` | float 1.2 | float 1.2 |
| `1e3` | float | depends on the parser |
| empty, `~` | null | null |

Quoting is the portable answer.

## Block scalars

| Header | Line breaks | Final newline |
|---|---|---|
| `\|` | kept | one |
| `\|-` | kept | none |
| `\|+` | kept | all trailing |
| `>` | folded to spaces | one |
| `>-` | folded to spaces | none |

If the first line begins with spaces, give the indent explicitly (`|2`).

## Structure

- `---` separates documents. Some tools read only the first.
- Aliases must follow their anchor in the same document.
- An empty value is null, not `""` or `{}`; write what you mean.

## Tool notes

- **Kubernetes:** `true`/`false`; quote annotation and label values and env `value`. Keep manifests
  minimal and related objects together.
- **GitHub Actions:** quote an `if:` that starts with `!`; quote version numbers in `matrix`;
  `on:` is a key that 1.1 parsers read as a boolean.
- **Helm values:** quote in templates with `quote`; large integers can render in exponent form.
