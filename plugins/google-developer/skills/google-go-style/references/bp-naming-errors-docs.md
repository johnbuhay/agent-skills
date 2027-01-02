# Best practices: naming, errors, documentation (auxiliary)

From [Go Style Best Practices](https://google.github.io/styleguide/go/best-practices): neither
canonical nor normative. Encouraged where they fit; do not cite them as requirements.

## Contents

Function names · Test double names · Shadowing · Util packages · Error structure · Adding
information · `%w` placement · Logging · Initialization and panics · Documentation · Signal
boosting

## Function and method names

Avoid repeating at the call site. Usually omit: input and output types (unless colliding), the
receiver's type, whether something is a pointer, the package name, the receiver's name, parameter
names, result names and types. `yamlconfig.Parse`, `(c *Config) WriteTo`, `Override(dest,
source)`, `Transform`. Add detail only to distinguish similar functions (`WriteTextTo`,
`WriteBinaryTo`).

- Functions returning something get noun-like names (`JobName`, no `Get`).
- Functions doing something get verb-like names (`WriteDetail`).
- Variants differing only by type put it at the end (`ParseInt`, `ParseInt64`); a clear primary
  version may omit it (`Marshal`, `MarshalText`).

## Test double and helper packages

- Append `test` to the production package (`creditcardtest`). With Bazel mark it `testonly`.
- One double of one type: `creditcardtest.Stub`, not `StubService` or
  `StubCreditCardService`.
- Several behaviours: name by behaviour (`AlwaysCharges`, `AlwaysDeclines`).
- Doubles for several types: `StubService`, `StubStoredValue`.
- A local variable holding a double may be prefixed to distinguish it (`spyCC`).

## Shadowing

The guide uses two informal terms.

- **Stomping:** `:=` reuses an existing variable in the same scope (`ctx, cancel :=
  context.WithTimeout(ctx, ...)`). Fine when the old value is no longer needed.
- **Shadowing:** `:=` in a new scope makes a new variable, and code after the block sees the
  original. A conditional `ctx, cancel := context.WithTimeout(...)` inside `if` is a bug;
  declare `var cancel func()` and assign with `=`.
- Intentional shadowing is allowed; a new name is often clearer.
- Do not name variables after standard packages (`url`) except in very small scopes, and avoid
  package names that force clients to rename or shadow.

## Util packages

Name packages for what they provide; judge by the call site (`spannertest.NewDatabaseFromFile`,
`elliptic.Marshal`). `util`, `helper`, `common` alone are usually poor (they may be part of a
name).

## Error structure

If callers need to tell errors apart, give the error structure; never have them match strings.

- Simplest: exported sentinel values (`ErrDuplicate`), compared with `==`, or `errors.Is` once
  wrapped.
- Extra data callers need goes in fields (`os.PathError`).
- Other forms are fine; with `status`, use canonical codes.
- Ignoring an error is usually wrong; keeping only the first of related errors is a reasonable
  exception (`errgroup`).

## Adding information

- Add what you know and the caller or callee might not. Do not repeat what the underlying error
  already says (os errors include the path).
- No annotation that only says it failed (`"failed: %v"`): return `err`.
- State the action, without "failed to", "couldn't", "unable to". Where one function does
  several things, make each message distinct (`load certificate`, `apply certificate from %s`).

### `%v` or `%w`

| Use | When |
|---|---|
| `%v` | Human annotation or logging; a fresh error that hides the original; at system boundaries (RPC, IPC, storage), translating into a canonical error space |
| `%w` | Helpers inside the application that add context but keep `errors.Is` / `errors.As` working; underlying errors your API documents and tests as part of its contract |

At boundaries, translating (for example to gRPC status codes) is often better than wrapping raw
internal errors. `errors.Unwrap` is generally not recommended (no multi-error support).

### Placement of `%w`

Prefer the end, `"...: %w"`, so the printed order matches the chain (newest first). Exception:
sentinel categories may go first, so the category is seen at once:
`fmt.Errorf("%w: invalid character in header: %v", ErrParseInvalidHeader, err)`.

## Logging errors

- Say what went wrong with the information needed to diagnose it.
- Do not both log and return; let the caller decide (it may rate-limit, recover or stop). The
  cost is that the log line points at the caller.
- Beware of personal data in logs.
- Use error level sparingly: it flushes and costs more, and it should mean actionable.
- For alerting, monitoring beats hoping someone reads a log.
- **Verbose levels:** agree a convention (V(1) a little extra, V(2) tracing, V(3) state dumps).
  Guard expensive arguments with `if log.V(2) { ... }`; `log.V(2).Infof("%v", expensive())`
  evaluates them regardless.

## Initialization, checks and panics

- Initialization errors (flags, config) go up to `main`, which calls `log.Exit` with an
  actionable message, generally not `log.Fatal`.
- Libraries return errors rather than abort, especially transient ones.
- On an invariant violation that leaves state unrecoverable, `log.Fatal` is most reliable;
  `panic` lets deferred functions deadlock or corrupt further.
- Do not recover panics to keep running: state may be corrupt. Monitor and fix. (`net/http`
  recovering handler panics is considered a historical mistake.)
- Do not call log functions before flags are parsed; in `init` or `Must` functions a panic is
  acceptable instead.

### When panic is acceptable

- Signalling API misuse, as `reflect` does or an out-of-range index does.
- Internal to a package (parsers), with a matching top-level `recover` that turns your own panic
  type into an error and re-panics anything else. It never crosses the package boundary or
  becomes API. Manage resources in the unwound code (close, unlock).
- `panic("unreachable")` after `log.Fatal` when the compiler cannot see it does not return.

## Documentation

- Do not describe every parameter or field; document the error-prone or non-obvious ones and why.
  Consider the audience: maintainers, newcomers, external users, yourself later.
- **Contexts:** cancellation interrupting the function, returning `ctx.Err()`, is implied.
  Document if it returns something else (such as `nil`), if something else also stops it (a
  `Stop` method), or if it expects something of the context's lifetime, lineage or values
  (avoid designing such demands).
- **Concurrency:** read-only operations are assumed safe, mutating ones unsafe; do not restate.
  Document when it is unclear which an operation is (an LRU lookup mutates), when the API
  provides synchronization (conventionally on the type), and what you require of user-supplied
  interface implementations.
- **Cleanup:** state what the caller must release, and how if unclear (`Stop`,
  `resp.Body.Close()`).
- **Errors:** document significant sentinels and types, and whether a type is returned as a
  pointer (matters for `errors.As` and `cmp`). Package-wide conventions go in the package
  comment. The signature still says `error`.
- **Preview** documentation before and during review.
- **Godoc formatting:** blank comment line between paragraphs; runnable examples in test files;
  extra indentation for verbatim blocks (also lists and tables); a single capitalized line
  without punctuation other than parentheses and commas, followed by a paragraph, is a heading.

## Signal boosting

Where a line looks like a common idiom but is not (`err == nil`), add a comment such as
`// if NO error`.
