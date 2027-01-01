# Decisions: errors and language (normative, not canonical)

From [Go Style Decisions](https://google.github.io/styleguide/go/decisions). Subordinate to
[style-guide.md](style-guide.md). Newer language features are in
[modern-practice.md](modern-practice.md), which is not Google text.

## Contents

Returning errors · Error strings · Handling · In-band errors · Error flow · Literals · Nil slices ·
Line breaks · Conditionals and loops · Copying · Panic and Must · Goroutines · Interfaces ·
Generics · Pass values · Receiver type · switch and break · Synchronous functions · Aliases ·
`%q` and `any` · Flags · Logging · Contexts · crypto/rand

## Returning errors

- A function that can fail returns `error` as its last result; `nil` means success.
- When an error is returned, callers treat other results as unspecified unless documented.
- Exported functions return the `error` type, not a concrete type: a nil concrete pointer wrapped
  in an interface is not nil.
- A function taking a `context.Context` should usually return an error, so callers can detect
  cancellation.

## Error strings

Not capitalized (unless starting with an exported name, proper noun or acronym) and no final
punctuation, because they are embedded in other text. Full displayed messages (logs, test
failures, API responses, UI) should typically be capitalized, unless starting with an unexported
identifier.

## Handling errors

Choose deliberately; discarding with `_` is not usually appropriate. Handle it now, return it, or
in exceptional cases call `log.Fatal` or, if truly necessary, `panic`. In the rare case of
ignoring one (documented never to fail), comment why it is safe.

## In-band errors

Do not signal failure with `-1`, `""` or `nil`. Return an extra final value, an `error` or an `ok`
bool: `func Lookup(key string) (value string, ok bool)`. That also stops `Parse(Lookup(key))`
compiling. Some standard library string functions do use in-band values; Google code generally
should not.

## Indent error flow

Handle errors first and continue unindented; the same for any block ending in `return`, `panic`
or `log.Fatal`. No `else` holding the normal path. If a variable is used for more than a few
lines, do not declare it in the `if` initializer:

```go
x, err := f()
if err != nil {
	return err
}
// long use of x
```

## Literal formatting

Prefer composite literals to building values field by field.

- **Field names** are required for struct types from other packages (field order is not usually
  part of an API). Optional for package-local types; use them when clearer, almost always for
  large structs.
- **Braces:** a closing brace sits on a line indented like its opening line. In multi-line
  literals end the last value with a comma and put `}` on its own line.
- **Cuddled braces** (`[]*Type{{` ... `}, {` ... `}}`) only for slice and array literals, when
  indentation matches and the inner values are literals or proto builders.
- **Repeated type names** may be omitted in slices and maps (`gofmt -s`); repeating can help for
  unfamiliar, widely separated types.
- **Zero-value fields** may be omitted when clarity is kept; a good API then shows only what is
  set. In test tables omit irrelevant fields (error fields in success cases), but keep a zero
  value that matters to understanding the case.

## Nil slices

For most purposes nil and empty behave alike.

- Declare an empty local slice as `var t []string`, not `t := []string{}` (preferred, especially
  for return values).
- APIs must not make callers distinguish nil from empty; test with `len(s) == 0`, not
  `s == nil`. When designing interfaces, avoid the distinction.

## Indentation confusion and line breaks

- Do not break a line so that the rest aligns with an indented block; if unavoidable, leave space
  that sets the block's code apart from the wrapped line.
- Keep a function signature on one line. Shorten long calls by extracting locals.
- Do not split calls only for length; split by meaning when it helps (for example coordinates in
  groups, or a format string followed by its arguments on following lines). If an API cannot
  change or a call is unusual, breaking it for understanding is always allowed.
- Avoid comments on individual arguments (`42, // Port`); use an option struct or document the
  function.
- Do not split long string literals for length.

## Conditionals and loops

- Do not line-break an `if`. Extract operands into named booleans when short-circuiting is not
  needed; extract repeated subexpressions.
- With closures or struct literals inside `if`, keep braces matched (`}); err != nil {`).
- Do not insert artificial breaks in `for`; let it be long, or move a condition into the body
  with `break`.
- `switch` and `case` stay on one line. If excessively long, put all cases on indented lines and
  follow with a blank line.
- Variable on the left of `==`: `result == "foo"`, not Yoda style.

## Copying

Be careful copying a struct from another package: `sync.Mutex` must not be copied, and a copied
`bytes.Buffer` may alias the original. Generally do not copy a `T` whose methods are on `*T`;
value receivers can hide the copy. APIs with uncopyable fields should take and return pointers.

## Panic, exit and Must

- Do not use `panic` for normal errors; return errors.
- In `main` and initialization, consider `log.Exit` for errors that end the program, such as bad
  configuration (no stack trace needed). It skips deferred functions.
- For "impossible" conditions (bugs review and tests should catch), returning an error or
  `log.Fatal` is reasonable. See also the panic section of
  [bp-naming-errors-docs.md](bp-naming-errors-docs.md).
- `MustXyz` / `mustXyz` helpers stop the program on failure. Call them early at startup
  (`regexp.MustCompile`, package-level values), not on user input or where an error should be
  checked, such as most request handlers, or where refactoring would allow normal handling.
- Test helpers may use the same name, call `t.Helper` and stop with `t.Fatal`; useful for values
  inside table entries.

## Goroutine lifetimes

Make it clear when, or whether, each goroutine exits.

- Blocked sends and receives leak; the collector does not reclaim them.
- Goroutines left running cause panics (send on closed channel), data races on inputs still in
  use, and unpredictable memory.
- Keep synchronization within a function and factor logic into synchronous functions. If it is
  still not obvious, document when and why goroutines exit.
- Usual tools: a `context.Context` to cancel, and a `sync.WaitGroup` so none outlives the
  function.

## Interfaces

- Do not create one before a real need; think about behaviour, not patterns like "service" or
  "repository".
- Do not wrap RPC clients in hand-written interfaces for abstraction or testing; use real
  transports.
- Do not export test doubles or back doors just for testing; test through the real public API.
- If the real thing is impractical, provide test configurations or doubles in a dedicated package
  (like `spannertest`).
- Keep them small; document contract, edge cases and errors; unexported if only used inside.
- The consumer defines the interface with only the methods it uses. The producer may export it
  when the interface is the product (a common protocol).
- Accept interfaces, return concrete types. Returning an interface is sometimes right:
  encapsulation (`error`), command, chaining, factory and strategy patterns.

## Generics

Allowed where they meet real requirements; often slices, maps and interfaces do as well.

- Document exported generic APIs, preferably with runnable examples.
- If only one type is instantiated, write it for that type first.
- Do not build DSLs, especially error-handling frameworks or assertion libraries.
- If types share a useful interface, model with the interface. Otherwise, rather than `any` plus
  many type switches, consider generics.

## Pass values

Do not pass a pointer to save a few bytes: if the function only reads `*x`, pass the value
(`*string` and `*io.Reader` are typical mistakes). Not for large or growing structs; protocol
buffer messages are generally passed by pointer.

## Receiver type

Correctness beats speed or simplicity. When in doubt, use a pointer.

| Receiver | Use |
|---|---|
| Method mutates it | pointer (required) |
| Contains `sync.Mutex` or other uncopyable field | pointer (required) |
| Large struct or array | pointer |
| Elements point to data that may be mutated | prefer pointer, to show intent |
| Concurrent changes must be visible / invisible | pointer / value |
| Slice not resliced or reallocated | value |
| Map, function, channel | value |
| Built-in type not modified | value |
| Small, immutable, no pointers (like `time.Time`) | usually value |

Prefer a type's methods to be all pointer or all value. Do not choose by assumed performance;
benchmark when it matters.

## switch and break

No unlabelled `break` at the end of a clause (Go does not fall through); comment an empty clause
instead. `break` in a `switch` inside a `for` leaves only the switch: label the loop.

## Synchronous functions

Prefer them: results returned directly, callbacks and channel work finished before return. They
keep lifetimes local and are easier to test. Callers can add concurrency; removing it is hard or
impossible.

## Type aliases

`type T1 T2` defines a type; `type T1 = T2` aliases one. Aliases are rare, mainly for moving
packages; do not use them otherwise.

## %q and any

Prefer `%q` to quoting by hand, particularly where a value may be empty or hold control
characters. Prefer `any` to `interface{}` in new code.

## Flags

- Flag names prefer snake_case (`poll_interval`); the Go variable is MixedCaps
  (`pollInterval`). Google uses an internal variant of `flag`.
- Define flags only in `main` or equivalent. Configure libraries through Go APIs; importing one
  must not add flags. If unavoidably broken, the flag name must name its package.
- Global flag variables go in their own `var` group after the imports.

## Logging

Google code uses a variant of `log` (open source: `glog`), with `log.Fatal` (stack trace) and
`log.Exit` (none) and no `log.Panic`. Prefer the non-formatting call when there is nothing to
format. It is not the standard library `log`.

## Contexts

- First parameter. Exceptions: HTTP handlers (`req.Context()`), streaming RPCs (from the
  stream), tests, benchmarks and fuzz targets (`t.Context()`), and entry points (`main`, or
  `init` in libraries), which use `context.Background()`.
- Elsewhere take the caller's context. Libraries should not create `context.Background()` unless
  implementing a server framework; prefer detaching from an existing one.
- Applies to test helpers too.
- No context struct fields. Pass it to each method. Sole exception: matching an interface in the
  standard library or a third party library.
- In tests prefer `t.Context()` of the innermost test; pass it to helpers and doubles. It is
  cancelled before `Cleanup` functions run: use `context.Background()` or
  `context.WithoutCancel` there.
- One context may be shared by calls with the same deadline, credentials and trace.
- **No custom context types, and no other interface in place of `context.Context` in signatures.
  No exceptions.** Put application data in parameters, the receiver, globals, or a context value
  if it truly belongs there.

## crypto/rand

Never generate keys, even throwaway ones, with `math/rand`. Use `crypto/rand`, encoding bytes as
hex or base64 for text.
