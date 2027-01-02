# Classes and functions

From the Google C++ Style Guide, restated.

## Contents

- [Constructors and conversions](#constructors-and-conversions)
- [Copy and move](#copy-and-move)
- [struct, class, pair](#struct-class-pair)
- [Inheritance](#inheritance)
- [Operator overloading](#operator-overloading)
- [Access and declaration order](#access-and-declaration-order)
- [Inputs and outputs](#inputs-and-outputs)
- [Function size, overloads, defaults, return syntax](#function-size-overloads-defaults-return-syntax)

## Constructors and conversions

- Constructors never call virtual functions.
- Avoid initialization that can fail if you cannot signal the error. Terminating may be appropriate
  for your code; otherwise use a factory function or `Init()`. Avoid `Init()` on objects with no
  other states that affect which public methods may be called.
- Do not define implicit conversions. Mark conversion operators and constructors callable with one
  argument `explicit`.
- Exceptions: copy and move constructors should not be `explicit`; constructors that cannot be called
  with one argument may omit it; those taking a single `std::initializer_list` should omit it.
- Types that are interchangeable representations of one value may need an implicit conversion: ask
  project leads for a waiver.

## Copy and move

- The public API makes clear whether a class is copyable, move-only, or neither, usually by
  declaring or deleting operations in `public:`.
  - Copyable: declare the copy operations (may also declare moves for efficiency).
  - Move-only: declare the move operations.
  - Neither: delete the copy operations.
  - Declaring all four is permitted, not required. An assignment operator needs its constructor.
- May be omitted only when obvious: no private section (struct or interface base); a base that is
  clearly not copyable or movable (an interface base that leaves them implicit does not make
  subclasses clear). If one of a copy (or move) pair is declared, declare or delete the other.
- Do not make a type copyable or movable if the meaning is unclear to a casual user or the cost is
  unexpected. Do not add moves to a copyable type unless significantly cheaper.
- Design copyable types so the defaults are correct, and review defaults like any code.
- To avoid slicing, prefer abstract base classes (protected constructor or destructor, or a pure
  virtual). Prefer not to derive from concrete classes.

## struct, class, pair

- `struct` is for passive data with all fields public, possibly constants, constructors,
  destructor and helpers that require and enforce no invariants. The type has no invariants between
  fields, though users may have requirements on particular uses.
- With invariants, more behaviour, or wide visibility and expected evolution, use `class`. If in
  doubt, `class`.
- `struct` is also fine for stateless types: traits, metafunctions, some functors.
- Prefer a `struct` to `pair` or `tuple` when elements can have meaningful names. Pairs and tuples
  suit generic code or existing APIs.

## Inheritance

- Composition is often better. Use implementation inheritance sparingly, for "is-a".
- All inheritance is `public`; for private inheritance, hold a member instead. `final` is allowed.
- Limit `protected` to member functions subclasses need. Data members are `private`.
- Annotate overrides with exactly one of `override` or (less often) `final`, without `virtual`.
- Multiple inheritance is permitted; multiple implementation inheritance strongly discouraged.

## Operator overloading

- Overload only when the meaning is obvious and matches the built-in operator (no `|` as a pipe).
- Only on your own types, in the same files and namespace as the type. Avoid templated operators
  where possible. Define related operators consistently.
- Prefer non-member non-modifying binary operators, so conversions apply to both sides.
- For equality-comparable types define non-member `operator==` and document equality. With one
  obvious order you may define a consistent `operator<=>`. Prefer no other comparison operators.
- Do not avoid operators that fit (`==`, `=`, `<<` over `Equals`, `CopyFrom`, `PrintTo`), and do
  not add them just for a library: give `std::set` a comparator instead of inventing `<`.
- Never overload `&&`, `||`, `,`, unary `&`.
- No user-defined literals, neither yours nor others', including the standard library's (`"x"sv`).

## Access and declaration order

- Data members of classes are `private` unless constants. Google Test fixtures defined in a `.cc`
  may use `protected`; fixtures in headers use `private`.
- `public:`, then `protected:`, then `private:`; omit empty ones.
- Within each, group alike declarations, preferably: types and aliases (including nested types and
  friend types); (structs only, optionally) data members; static constants; factory functions;
  constructors and assignment; destructor; other functions, including friends; other data members.
- Usually only trivial, or performance-critical and very short, methods are defined inline in the
  class.

## Inputs and outputs

- Prefer return values to output parameters.
- Prefer returning by value, then by reference. Avoid returning a raw pointer unless it can be null.
- Non-optional inputs: usually value or `const T&`. Non-optional outputs and in/outs: usually
  reference.
- Optional by-value input: `std::optional`. Optional input that would have been a reference:
  `const T*`. Optional output or in/out: `T*`.
- Avoid requiring a reference parameter to outlive the call (it can bind to a temporary). Remove the
  lifetime need, for example by copying, or take a pointer and document lifetime and non-null.
- Put inputs before outputs, even for new parameters. Not a hard rule: in/outs, consistency with
  related functions, and variadics may require otherwise.

## Function size, overloads, defaults, return syntax

- Prefer small, focused functions. No hard limit; past about 40 lines consider splitting.
- Overload only if a reader at the call site need not work out which overload is chosen: variants
  have the same semantics and may differ in types, qualifiers or argument count. Prefer to document
  the set with one comment before the first declaration; per-overload notes are fine where helpful.
  Consider `std::string_view` instead of `const std::string&` plus `const char*`.
- Default arguments: banned on virtual functions and where the default may evaluate differently
  each time (`n = counter++`). Elsewhere allowed if the readability gain beats the downsides; same
  restrictions as overloading. When in doubt, overload.
- Use leading return types. Trailing `-> T` only where required (lambdas) or much more readable,
  which is rare and mostly complex template code.

_Created using Anthropic Claude._
