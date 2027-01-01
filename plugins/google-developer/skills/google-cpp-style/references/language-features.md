# Language features and libraries

From the Google C++ Style Guide, restated.

## Contents

- [Ownership and rvalue references](#ownership-and-rvalue-references)
- [Friends, exceptions, noexcept, RTTI](#friends-exceptions-noexcept-rtti)
- [Casts, streams, increment](#casts-streams-increment)
- [const and constexpr](#const-and-constexpr)
- [Numbers, portability, literals](#numbers-portability-literals)
- [Macros](#macros)
- [Type deduction](#type-deduction)
- [Initializers and lambdas](#initializers-and-lambdas)
- [Templates, concepts, modules, coroutines](#templates-concepts-modules-coroutines)
- [Ranges and libraries](#ranges-and-libraries)
- [Aliases and switch](#aliases-and-switch)
- [Tools and Google-specific notes](#tools-and-google-specific-notes)

## Ownership and rvalue references

- Prefer a single fixed owner, preferably the code that allocated. Give others a copy, or a pointer
  or reference without ownership. Transfer ownership with `std::unique_ptr`.
- No shared ownership without a very good reason, such as avoiding expensive copies where the gain
  is significant and the object immutable (`std::shared_ptr<const Foo>`). Prefer `std::shared_ptr`
  when sharing. Never `std::auto_ptr`.
- Use `&&` only for: move constructor and assignment; `&&`-qualified methods that consume `*this`
  (ordinary parameters to consume are passed by value); forwarding references with `std::forward`;
  overload pairs `const Foo&` and `Foo&&`. Passing by value is usually preferred; show evidence
  before complicating code for speed.

## Friends, exceptions, noexcept, RTTI

- Friends are allowed within reason, usually defined in the same file (builders, tests). Most
  interaction should be through public members.
- Do not use C++ exceptions, nor `std::exception_ptr` or `std::nested_exception`. The reason is
  practical (existing code is not exception-safe); Windows code has an exception to this rule.
- `noexcept` where useful and correct: a throw would be fatal. It matters for move constructors;
  discuss other significant performance uses with leads. With exceptions disabled prefer
  unconditional `noexcept`; otherwise a simple condition that is false only when it can throw.
  Simplicity beats covering every throwing case: document that a throwing hasher is unsupported.
- Avoid RTTI (`typeid`, `dynamic_cast`); free use in unit tests; think twice in new code. Prefer
  virtual methods or a Visitor. Where logic guarantees the type, `dynamic_cast` is free to use,
  and `absl::down_cast` is usually better. Type-switch chains are a design smell; do not hand-roll
  type tags.

## Casts, streams, increment

- No C casts except to `void`; `T(x)` only when `T` is a class type. Use the first that applies:
  1. `int64_t{x}` for arithmetic (refuses lossy conversion).
  2. `std::string(cord)` to convert to a class type.
  3. `absl::implicit_cast` for safe up-casts that need to be explicit.
  4. `static_cast` for value conversions, explicit up-casts, and down-casts you know are right.
  5. `absl::down_cast` for down-casts you know are right.
  6. `const_cast` to remove `const`.
  7. `reinterpret_cast` for unsafe pointer and integer conversions, only if you understand aliasing;
     also consider dereferencing and using `std::bit_cast`.
  8. `std::bit_cast` for type punning between same-size types.
- Streams only when best: ad hoc, local, human-readable, developer-facing. Follow existing tools;
  logging libraries beat `std::cerr`, `absl/strings` beats `std::stringstream`. Not for external
  users or untrusted data. Avoid stateful features (`imbue`, `xalloc`, `register_callback`); format
  with `absl::StreamFormat` and similar, not manipulators.
- Overload `<<` only for value types, printing the user-visible value, not internals (use
  `DebugString()` for those).
- Use `++i` and `--i` unless the postfix result is needed.

## const and constexpr

- Strongly recommended in APIs wherever accurate: `const T&` and `const T*` for unmodified
  arguments; methods `const` unless they change logical state, expose it mutably, or cannot be
  called concurrently. No top-level `const` on by-value parameters in declarations.
- `const` on locals is neither encouraged nor discouraged.
- All `const` methods of a class should be safe to call concurrently; if that is not feasible,
  document the class as thread-unsafe.
- `const int*` is encouraged over `int const*`, not required; follow nearby code.
- `constexpr` for true constants and functions supporting them; `constinit` for constant
  initialization of mutable variables; `consteval` for compile-time-only code. Do not complicate
  functions to make them `constexpr`, or use these to force inlining.

## Numbers, portability, literals

- Only `int` among built-in integer types; assume at least 32 bits, no more. Use `<stdint.h>` types
  for other sizes, `int64_t` for anything that could reach 2^31, including intermediates. `size_t`
  and `ptrdiff_t` where appropriate. Prefer to omit `std::` on `int64_t` and friends. When in doubt
  choose the larger type, and convert with care (conversions and promotions can cause undefined
  behaviour and security bugs).
- Unsigned only for bit patterns or modular arithmetic, never to say "non-negative" (assert
  instead). Avoid mixing signedness; prefer iterators and containers to pointers and sizes.
  Container sizes must use a type large enough for any use.
- Only `float` and `double` (IEEE-754 binary32 and binary64); never `long double`.
- Write portable code that does not rely on one processor's CPU features: type-safe formatting
  (`absl::StrCat`, `absl::StrFormat`, streams) instead of the `printf` family; serialize (e.g.
  Protocol Buffers) instead of copying memory images; addresses in `uintptr_t`; `uint64_t{3} << 48`
  for 64-bit constants; no `short`, `long`, `long long`.
- `nullptr` for pointers, `'\0'` for the null char.
- Prefer `sizeof(variable)` to `sizeof(Type)`; `sizeof(Type)` for format code with no variable.

## Macros

- Avoid, especially in headers; use inline functions, enums, constants, references. Do not use for
  conditional compilation (header guards aside). Never declare parts of a C++ API with them
  (waiver needed).
- If you must, whenever possible: not in a `.h`; `#define` just before use and `#undef` after; do
  not `#undef` someone else's to replace it; avoid unbalanced expansions; prefer no `##` name
  generation.
- Exporting from a header is extremely strongly discouraged; any that is needs a globally unique
  upper-case project prefix.

## Type deduction

Use deduction only to make code clearer to a reader outside the project, or safer, never just to
save typing. `make_unique<Foo>()` is obvious; `MyWidgetFactory()` probably is not.

- Function template argument deduction: almost always fine.
- Locals: fine to drop obvious or irrelevant type text (factories, iterators). Where part of a type
  informs the reader, declare that part (`Widget& w = *it->second;`). Use structured bindings for
  map entries. Avoid `decltype(auto)` if anything simpler works.
- Return types: only for very small, narrow-scope functions and lambdas with few returns; public
  header functions almost never.
- Parameters: give a specific type if you can. `auto` parameters only in lambdas (obvious use or
  nearby); use `template <typename T>` for functions, and `[]<typename T>(T x)` when a lambda body
  needs the type.
- Structured bindings help by naming parts; if binding struct fields under other names, comment the
  field: `auto [/*count=*/n, /*name=*/s] = ...`.
- CTAD only for templates that opted in with an explicit deduction guide (`std` is presumed to),
  under the same rules as `auto`. Enforce with a compiler warning if one is available.

## Initializers and lambdas

- Designated initializers only in C++20 form: in declaration order.
- Lambdas are fine where appropriate.
  - Prefer explicit captures if the lambda may escape the scope.
  - `[&]` only when the lambda is obviously shorter-lived than all captures.
  - `[=]` only to bind a few obvious variables in a short lambda, never where it captures `this`
    implicitly (in member functions capture `this` explicitly or use `[&]`).
  - Captures capture existing variables. Do not use init captures to introduce new names or
    substantially change a name's meaning; declare a variable first, or write a function object.

## Templates, concepts, modules, coroutines

- Avoid complicated template programming; keep it to a few low-level components, hidden, commented,
  with usable error messages. Recursive instantiation, type lists, expression templates and SFINAE
  tricks suggest you have gone too far.
- Concepts sparingly, only where templates would have been used before C++20. Prefer standard
  concepts to traits (`std::integral`), `requires(Concept<T>)` to `std::enable_if`, and do not use
  `template <Concept T>`. Do not reimplement existing ones. New concepts are rare, internal, not in
  public headers or API boundaries, compiler-enforced (no semantic-only concepts), and do not
  restate the function body.
- Do not use C++20 modules.
- Coroutines only through libraries approved by project leads; do not write promise or awaitable
  types.

## Ranges and libraries

- No range views or factories: nothing from `std::views`/`std::ranges::views`, no `std::ranges`
  names containing `view`, no custom views, no `|` piping. Other `<ranges>` APIs are fine,
  including `std::ranges::subrange` and eager algorithms (`std::ranges::sort`, `transform`); use
  loops to filter.
- Not allowed: `<ratio>`, `<cfenv>`, `<fenv.h>`, `<filesystem>`.
- Third-party: follow surrounding code, then prefer Abseil, then the standard library, then
  first-party libraries, then other third party (following the third-party policy).
- No non-standard extensions (`__attribute__`, builtins, `#pragma`, inline asm, VLAs, `alloca`,
  `a ?: b`, statement expressions) except through a designated project portability header.

## Aliases and switch

- Prefer `using` to `typedef`.
- A header alias is public API unless in a function, a `private:` section or an internal
  namespace. Do not add one to save typing in the implementation. Document intent, including
  whether it stays identical to the aliased type. No public namespace aliases. Local aliases in
  `.cc` files, functions, private sections and internal namespaces are fine.
- A `switch` not on an enum always has `default`; if it should never run, treat it as an error. On
  an enum the compiler warns about unhandled values.
- Mark fall-through with `[[fallthrough]];` (not needed between adjacent empty case labels).

## Tools and Google-specific notes

- Use `cpplint.py` to find style errors; it has false positives and negatives.

_Created using Anthropic Claude._
