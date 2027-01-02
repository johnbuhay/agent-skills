---
name: google-go-style
description: Write, review and refactor Go to Google's Go Style Guide, Style Decisions and Best Practices, keeping their different authority levels apart. Use whenever the user asks for Google Go style or a Go readability review, asks to review or clean up Go names, doc comments, errors, interfaces, receivers, contexts or test failure messages, or asks whether some Go is idiomatic or what the style guide says, even if they do not mention Google.
license: CC-BY-3.0
metadata:
  short_description: Write and review Go in Google's style, with the three documents kept distinct.
  license_url: https://creativecommons.org/licenses/by/3.0/
  category: Development
---

<!--
Copyright (c) 2026 John Buhay
This work is licensed under the Creative Commons Attribution 3.0 Unported License.
To view a copy of this license, visit https://creativecommons.org/licenses/by/3.0/
-->

# Google Go style

Rules from Google's [Go style documents](https://google.github.io/styleguide/go/), plus current
practice that is not from Google. Say which is which in every review.

## Authority

| Document | Status | How to cite it |
|---|---|---|
| [Style Guide](https://google.github.io/styleguide/go/guide) | canonical and normative | A requirement |
| [Style Decisions](https://google.github.io/styleguide/go/decisions) | normative, not canonical | A reviewers' standard; may change; yields to the Guide |
| [Best Practices](https://google.github.io/styleguide/go/best-practices) | auxiliary | A suggestion with trade-offs; never a blocker on its own |

## Which rule wins

1. Style Guide, then Style Decisions, then Best Practices.
2. Where the Guide is silent, follow a consistent stance in the nearby file or package
   (local consistency). It never justifies line length limits or assertion libraries.
3. An existing local departure whose effect stays within one file: raise it and file a bug.
   Fix it first if the change would worsen or spread it, or add a bug.
4. Consistency breaks ties only; it overrides no other principle.

Idiomatic (familiar) Go is preferred to unidiomatic Go that does the same job. Do not nit-pick
every violation, and do not churn existing code just because guidance changed.

**With `go-development`:** that skill owns layout, libraries, lint configuration, concurrency
patterns, services, performance and releases. This one owns Google style. Where they differ
(for example `slog` against `glog`, or the choice of CLI library), the project decides, then
`go-development` for tooling and this skill for how code reads.

## Core rules

Principles, in priority order: **clarity, simplicity, concision, maintainability, consistency.**
This list is a summary that mixes documents: `gofmt`, `MixedCaps`, line length, least mechanism
and the principles are Guide; check the reference before citing any other item.

- `gofmt` everything. No line length limit; refactor instead of wrapping.
- `MixedCaps`; initialisms in one case (`URL`, `ID`); no `Get` prefix (unless the concept is "get", as in HTTP GET); name length follows scope.
- Do not repeat the package, receiver or type in a name. No `util`, `common`, `helper`.
- Doc comments on exported names, full sentences starting with the name; comments explain why.
- Least mechanism: language, then standard library, then a dependency.
- Return `error` last; lowercase strings without punctuation; handle errors first and keep the
  normal path unindented; no in-band errors; no string matching.
- No `panic` for ordinary errors.
- Every goroutine has a visible end; prefer synchronous functions.
- `context.Context` first, never in a struct, never a custom type.
- Interfaces only when needed, small, defined by the consumer; return concrete types.
- No assertion libraries. Failures read `F(input) = got, want want`; compare whole values with
  `cmp`; keep going after a mismatch.

## How to work

**Writing:** check the `go` line in `go.mod` first, then follow the rules above; open a reference
for anything less common.

**Reviewing:** report bugs first, then Style Guide departures, then Decisions, then Best
Practices as suggestions. For each give the line, what breaks or which rule in which document,
and the fix. Label anything from `modern-practice.md` as not from Google. Some guide examples do
not compile; do not copy them.

**Editing:** match the file's style where the Guide is silent. Offer wider cleanup as a separate change.

**Finish by running** `gofmt -l .`, `go vet ./...`, `go test ./...` and, if configured,
`golangci-lint run`. Say what you could not run.

## References

| File | Read it for | Authority |
|---|---|---|
| [references/style-guide.md](references/style-guide.md) | Principles and core guidelines | canonical |
| [references/naming-and-commentary.md](references/naming-and-commentary.md) | Names, comments, imports | normative |
| [references/errors-and-language.md](references/errors-and-language.md) | Errors, literals, goroutines, interfaces, receivers, contexts | normative |
| [references/testing-decisions.md](references/testing-decisions.md) | Test messages, comparisons, tables | normative |
| [references/bp-naming-errors-docs.md](references/bp-naming-errors-docs.md) | Naming, `%w`, logging, panics, documentation | auxiliary |
| [references/bp-code-design.md](references/bp-code-design.md) | Declarations, options, packages, global state, interfaces | auxiliary |
| [references/bp-testing.md](references/bp-testing.md) | Helpers, validation APIs, setup | auxiliary |
| [references/modern-practice.md](references/modern-practice.md) | Newer Go, guide errors, use outside Google | not Google |

## Source and license

Adapted from the Google Go Style Guide, Style Decisions and Best Practices, © Google, licensed
[CC BY 3.0](https://creativecommons.org/licenses/by/3.0/); code samples are licensed
[Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Rules are restated and condensed,
examples shortened or rewritten, and non-Google material added in `modern-practice.md`. Google
does not endorse this skill. Text as fetched on 2026-12-24 (last change to the source directory
2026-12-07).

_Created using Anthropic Claude._
