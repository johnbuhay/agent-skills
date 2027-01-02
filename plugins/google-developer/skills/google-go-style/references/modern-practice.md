# Modern practice

**Nothing in this file is Google text.** It records what has changed since parts of the guide
were written, errors found in its examples, and how the rules translate outside Google. Checked
on 2026-12-24 against go.dev, proxy.golang.org and the Go wiki. Newest release then: go1.27.5
(1.26.12 also supported).

## Contents

Check the Go version · Newer language and library features · Errors in the guide ·
Google-only items · Go wiki differences · Tooling

## Check the Go version first

Use a feature only if the module's `go` line allows it. `go fix ./...` (rewritten in 1.26 with
"modernizers") applies many of these; review the diff.

## Newer features that change how a rule is applied

| Since | Change | Effect on the guidance |
|---|---|---|
| 1.22 | Each loop iteration has new variables (modules declaring 1.22+) | The guide's "closure captures the loop variable" example of a nuance no longer applies to them |
| 1.22 | `for i := range n`; `math/rand/v2` | `math/rand/v2` is also unsuitable for keys |
| 1.23 | Range-over-function iterators, `iter.Seq` | Not covered by the guide |
| 1.24 | `t.Context()`, `t.Chdir`, `b.Loop()` | The guide already uses `t.Context()`; prefer `b.Loop()` to `b.N` loops |
| 1.24 | `crypto/rand.Read` never returns an error; `rand.Text()` | The `Key()` example's error branch is dead; use `rand.Text()` for text |
| 1.24 | `omitzero` JSON tag; `weak`; `runtime.AddCleanup`; `tool` directives | |
| 1.25 | `sync.WaitGroup.Go` | Replaces `Add(1)` / `defer Done()` pairs; the lifetime rule is unchanged |
| 1.25 | `testing/synctest` | Deterministic tests of concurrent and timed code |
| 1.26 | `new(expr)` | `new(42)` gives an `*int`; a helper such as `intPtr` is not needed |
| 1.26 | `errors.AsType[E]` | Type-safe form of `errors.As` |
| 1.27 | Generic methods (not in interfaces) | The "be wary of generics" rule applies to them too |
| 1.27 | `encoding/json/v2`, `uuid` | In v2 a nil slice encodes as `[]` by default; v1 (`encoding/json`) still encodes `null` |
| 1.27 | Goroutine leak profile (`/debug/pprof/goroutineleak`); vet flags `%w` of a pointer whose element type implements `error` | Helps check the goroutine rule |

## Errors in the guide's examples

Cite the rule, not these snippets.

| Document | Example | Problem |
|---|---|---|
| Decisions, handle errors | `var b *bytes.Buffer; n, _ := b.Write(p)` | Nil pointer: panics. Use `var b bytes.Buffer` |
| Decisions, receiver type | `func (u User) String() { return ... }` | Missing `string` result type |
| Decisions, Must functions | `mustMarshalAny(t, mypb.Object{})` | A message value does not satisfy `proto.Message`; pass `&mypb.Object{}`. The helper also names a variable `any` |
| Decisions, data-driven cases | `for _, test := tests` | Missing `range`; the default branch prints the unset `codex` instead of `test.codex` |
| Decisions, data-driven cases | `cmp.Equal(err, test.err)` | Use `errors.Is` or `cmpopts.EquateErrors`, as the guide's own error section says |
| Best practices, adding information | `if err := os.Open("settings.txt"); err != nil` (twice) | `os.Open` returns two values; does not compile |
| Best practices, `%v` at boundaries | `status.Errorf(codes.Internal, "couldn't find ...", status.ErrInternal)` | Argument without a verb; `status.ErrInternal` is not part of the gRPC `status` package as far as known |
| Best practices, when to panic | `parseInt` | No `return` statement; does not compile |
| Best practices, test doubles | `var spyCC creditcardtest.Spy` passed by value, then `spyCC.Charges` read | A value copy cannot record calls; use `&creditcardtest.Spy{}` |
| Best practices, variadic options | exported `var DefaultReplicationOptions` | Mutable package state, against the same document's global state advice |

## Google-only items: what to use elsewhere

| Guide says | Outside Google |
|---|---|
| `log.Exit`, `log.V`, "the log package" | That is `glog`-like. With `log/slog`: log and `os.Exit(1)` in `main`; levels instead of `V(n)`; `slog` has no `Fatal`. Standard `log.Fatal` prints no stack |
| Snake_case flag names | Follow the program's existing flags; hyphens or cobra's `--long-name` are common |
| Four import groups including protobufs | `goimports` does not create the protobuf or side-effect groups; keep them by hand |
| `nogo`, BUILD files, `go_library`, `testonly` | Bazel only |
| Internal context detachment package | `context.WithoutCancel` (1.21) |
| "Only `testing`; no third-party frameworks" | A team may have adopted `testify`; follow the project, and suggest rather than rewrite |
| Recommends `subcommands` | `google/subcommands` last released v1.2.0 in 2019; `cobra` v1.10.2 is maintained and common |

## Where the Go wiki differs

[Code Review Comments](https://go.dev/wiki/CodeReviewComments) and
[Test Comments](https://go.dev/wiki/TestComments) are community pages, largely matching Google.

- The wiki allows `import .` in one case (a `_test` package avoiding an import cycle); Google
  bans it.
- The wiki's empty slice advice notes a non-nil empty slice is wanted when v1 JSON must show
  `[]`.
- The wiki lists globals among places for application data; weigh that against the global state
  advice.
- The wiki also lists `api`, `types` and `interfaces` as meaningless package names.

## Tooling (current versions)

`gofmt` and `go vet` come with Go. golangci-lint v2.16.0, staticcheck (`honnef.co/go/tools`)
v0.8.2, govulncheck (`golang.org/x/vuln`) v1.11.0, gofumpt v0.12.0, go-cmp v0.7.0. Configuration
is in the `go-development` skill.

Tools check only part of this guide: formatting, some naming and error-string rules, unchecked
errors, copied locks, `Fatal` from goroutines. Clarity, names, API shape, lifetimes and failure
messages still need a reader.
