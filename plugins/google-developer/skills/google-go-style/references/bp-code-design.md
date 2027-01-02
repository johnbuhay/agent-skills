# Best practices: declarations, APIs, packages (auxiliary)

From [Go Style Best Practices](https://google.github.io/styleguide/go/best-practices): neither
canonical nor normative.

## Contents

Package size · Protobuf imports · Variable declarations · Size hints · Channel direction ·
Argument lists · Command-line interfaces · String building · Global state · Interfaces

## Package size

- Godoc shows one page per package. Types that clients need together belong together.
- Tightly coupled types in one package can share unexported details. If users must import both of
  two packages to use either, combine them.
- One package for everything is too big; conceptually distinct things get a small package, and
  `package.Type` should read well (`bytes.Buffer`).
- Files: avoid both thousands of lines and many tiny files. There is no one-type-per-file rule;
  a maintainer should be able to tell which file holds something. `doc.go` is optional.
- Separate directories per package help if you plan to open source a Bazel project.

## Protocol buffer imports

`pb` suffix for `go_proto_library`, `grpc` for `go_grpc_library`; usually one word (`foopb`,
`foogrpc`). Prefer whole, unambiguous words; if unsure, the proto package name up to `_go` plus
`pb`. New code avoids `xpb` or bare `pb`; existing code need not change.

## Variable declarations

- Non-zero initial value: `i := 42`, not `var i = 42`.
- Empty value ready for later use (including an unmarshal target): zero value, `var coords
  Point`, not `Point{X: 0, Y: 0}`.
- A pointer to a zero value: `new(T)` or `&T{}`; `new` hints that a literal would not work for
  non-zero values (buffers, protobufs).
- Known contents: composite literal. Maps must be initialized before writing (reading a nil map
  is fine).
- A struct may hold a `sync.Mutex` by value; then pass it by pointer and use pointer receivers.
  Locals of such types are fine, but declare a pointer from the start if it is returned or always
  addressed. Protobuf messages are pointers (`*pb.Bar` satisfies `proto.Message`).

## Size hints

Preallocate (`make([]Node, 0, 16)`) when performance analysis supports it; it is acceptable when
the final size is known, not required. Most code should not. Over-allocation wastes memory and
can slow things; benchmark.

## Channel direction

Declare `<-chan` or `chan<-` where possible: the compiler catches mistakes such as closing a
receive channel, and it shows ownership.

## Function argument lists

Do not let signatures grow long; same-typed neighbours get swapped. Consider splitting into
simpler functions first. Otherwise choose by how calls will look, mainly for exported APIs, and
weigh least mechanism.

### Option struct

A struct passed as the last argument (exported only if the function is): self-documenting,
defaults omitted, shareable, per-field docs, grows without breaking callers. Contexts never go in
it. Prefer when all callers set some options, many set many, or several functions share them.

### Variadic options

`func F(ctx, required, opts ...Option)`. Prefer when most callers set nothing, options are many
and rarely used, take arguments, need long documentation, can fail, or users may supply their
own. They cost much more code.

- Options take values rather than signalling by presence (`FailFast(enable bool)`, not
  `EnableFailFast()`; an enum argument, not one function per value).
- Apply in order; the last wins for non-cumulative options.
- The option's parameter type is usually unexported, so only the package defines options.
- The guide's example documents each option's default and repeat behaviour.

## Command-line interfaces with subcommands

`subcommands` (Go flag conventions, simple) is recommended if you have no other preference;
`cobra` (getopt conventions, more features) is common outside Google. Cobra commands use
`cmd.Context()`, not `context.Background()`. A package per subcommand is usually unnecessary.
Keep library code separate from the CLI.

## String building

| Case | Use |
|---|---|
| A few strings | `+` |
| Formatting | `fmt.Sprintf`; `fmt.Fprintf` straight to an `io.Writer` |
| Complex layout | `text/template` or `safehtml/template` |
| Built up piece by piece | `strings.Builder` (linear, not quadratic) |
| Multi-line constant | backquoted literal |

## Global state

Libraries should not force clients to use global state or export package variables that change
behaviour for everyone. Offer instances that callers create and pass explicitly
(`sidecar.New()`). This matters most for infrastructure libraries.

Problem forms: package variables; global service locators; callback registries; client
singletons for backends and storage. Legacy and standard library examples are not precedent.

**Unsafe when** otherwise independent functions interact through it; tests interact; users want
to swap it for tests; or call order matters (`init`, flag parsing).

**Safe only when** those are avoided and the state is logically constant, or observably stateless
(a private cache), or does not leak outside the process (sidecars, shared files), or nothing
predictable is expected. `image.RegisterFormat` is an example.

**A default instance** for convenience is acceptable, not recommended: clients can still create
isolated instances; the global API is a thin proxy (`http.Handle`); only binaries use it, not
libraries (except while migrating); invariants are documented and enforced; and it can be reset.

## Interfaces

- Do not create one early; a "service" or "repository" does not require an `interface`. Reuse
  existing ones, including generated RPC ones, rather than wrapping them.
- Do not export test doubles or interfaces only for testing unless substitution is materially
  needed.
- Good reasons: two or more concrete types handled by the same logic; decoupling packages to
  break a cycle; narrowing a huge type to the methods a function needs.
- A cycle often means packages are wrongly divided; combining them is often better.
- Unexported unless external users need it (export is a commitment).
- The consumer defines it, with only what it uses; bigger means weaker.
- The producer exports it when it is the product (`io.Writer`, generated protobuf services), or
  to stop many packages declaring identical copies. It may live in an implementation-free
  package.
- Document by cognitive load: for one method the type comment usually suffices; for several,
  each method. Document unexported ones too.
- Return concrete types by default. Returning an interface is right for `error`; to restrict a
  surface whose extra methods would break integrity or lock in the implementation (not by rote);
  when the concrete type is chosen at run time (factory, strategy, chaining); or to break a
  cycle.
