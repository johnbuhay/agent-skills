# Ownership, signatures, errors, types, traits and macros

From the Google Rust Style Guide, restated. Binding for libraries, strong recommendations for
applications.

## Contents

Ownership · Inputs and outputs · Errors · Types · Traits · Important traits · Macros

## Ownership

- **Prefer unique ownership and borrowing to `Rc`/`Arc`.** Use them when the alternative would be
  unreasonably complex to write, understand or maintain; settle that in review.
- **Clone only when you need a deep copy**, not instead of borrowing. If borrowing becomes
  excessively complex, `.clone()` is a pragmatic choice; weigh performance. Cloning an `Rc` or
  `Arc` is normal and not covered.

## Inputs and outputs

Borrow the data, not its wrapper (exception: non-linear text such as Rope or Cord):

| Use | Not |
|---|---|
| `&T` | `&Box<T>` |
| `&[T]` | `&Vec<T>` |
| `&str` | `&String` |
| `Option<&T>` | `&Option<T>` |

**Returns:** prefer an iterator (concrete or `impl Iterator`) to `Vec<T>` where possible.
Return `Vec<T>` when most callers need one, the implementation builds one naturally, random
access is likely, a `for` loop is clearer and the allocation does not matter, the purpose is to
make a new collection, or the vector already exists. Applications may return `Vec<T>` when it is
simpler and the flexibility is not clearly needed.

**Parameters:** highly reusable library code that only iterates should take an iterator or
`impl IntoIterator`. Applications may take `&[T]` when that is simpler.

**`impl Into<T>`:** consider it in library APIs when callers likely hold various types and call
site ergonomics matter most. Weigh code size, signature complexity and inference trouble. Not a
goal in itself; application code should almost never use it.

**`bool` parameters:** use an enum when the meaning is not obvious. If you keep a `bool`,
consider an inline comment at the call: `connect(host, /* verify_tls= */ true)`.

## Errors

| Mechanism | For |
|---|---|
| `Option` | Simple, expected failure with an obvious cause (`checked_add`) |
| `Result` | Recoverable failure where the caller needs the reason, often external (I/O) |
| `panic!` | A bug: violated invariant or precondition, fixed in code, not handled |

Some codebases avoid panics and report broken invariants through `Result`. Developer-facing
binaries may panic on non-fatal errors, and tests may panic to assert.

## Types

- **Newtype, not alias**, when semantics differ notably, the type deserves its own API, you may
  change the underlying type (especially with users you do not control), or values are easy to
  mix up (`Day`, `Month`, `Year`).
- **Named fields over tuples** and multi-field tuple structs. Exceptions: single-field newtypes;
  very local use with no chance of confusion.

## Traits

- **Add trait impls:** low-level libraries anticipate needs; applications add them when needed.
- **Use standard traits** when a method has their purpose and behavior: `impl FromStr for Foo`
  rather than only an inherent `from_str`. Having both is acceptable for discoverability.
- **Derive** instead of hand-writing whatever `#[derive]` can express.
- **Generics over `dyn Trait`** for parameters in libraries, except where code size matters. Why:
  no vtable or fat pointer, inlining works, and some traits are not dyn compatible.
- **Define a trait only** to bound generics, to accept or return `impl`/`dyn Trait`, or as an
  extension trait. Otherwise use an inherent `impl`. Never just to organize code.
- **Extension traits** (only add methods to another crate's type, not used as bounds or `dyn`)
  end in `Ext`. The owner of the type should own the extension, to avoid method clashes; except
  for methods expected to become well known and very valuable. This is about extension traits
  only: input traits such as `DateLike` implemented on foreign types are normal. A blanket
  `impl<T: ForeignTrait> ForeignTraitExt for T` is in effect adding default methods.
- **Pair an important `From` impl** that is a primary constructor with `new`, `new_from_foo` or
  `from_foo`.
- **Option structs** (all public fields, a bag of options) implement `Default`, so callers can
  write `Options { retries: 3, ..Default::default() }`.

## Important traits

| Trait | Guidance |
|---|---|
| (public-field types) | Consider implementing the traits that all the fields implement |
| `Copy` | When the type will clearly stay `Copy`. Error types: whenever possible |
| `Clone` | Most types, unless they stand for an external resource |
| `Default` | If there is a `new()` or a natural default |
| `PartialEq`/`Eq` | For `==`, prefer `PartialEq` over `Eq`; `Eq` also promises reflexivity |
| `PartialOrd`/`Ord` | For `<`, prefer `PartialOrd`; `Ord` promises a total order |
| `Hash`, `Eq` | Likely map or cache keys; add `Ord` if there is a clear total order |

## Macros

Prefer, in order: ordinary functions, types, traits and modules; `macro_rules!`; other code
generation (`genrule`); procedural macros. Macros weaken IDE and code search, create dialects,
make large-scale changes harder and are harder to write correctly. `macro_rules!` works on the
syntax tree, so it is less fragile than generating text.

_Created using Anthropic Claude._
