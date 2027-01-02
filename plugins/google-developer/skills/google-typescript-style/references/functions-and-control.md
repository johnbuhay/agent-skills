# Functions, control flow, errors

From the [guide](https://google.github.io/styleguide/tsguide.html), restated. An unmarked
statement is *must*.

## Contents

Functions · Arrow functions and `this` · Parameters · `this` · Literals and coercion · Control
flow · Errors · Switch and equality · Assertions · try blocks · Decorators · Banned features

## Functions

- *Prefer* function declarations for named functions. An arrow *may* be used, e.g. when it needs a
  type annotation (`const search: SearchFunction = (a, b) => ...`).
- Nested functions *may* be declarations or arrows; in method bodies arrows are preferred (outer
  `this`).
- No function expressions. Exception: *may*, only if `this` has to be rebound (itself
  discouraged), or for generators.
- Write small, focused functions. No hard limit; past about 40 lines, consider splitting.
- No blank line at the start or end of a body; single blank lines *may* group statements,
  sparingly.
- Generators *should* attach `*` to the keyword: `function* foo()`, `yield* iter`.
- Parentheses around a single arrow parameter are recommended, not required.
- No space after `...`.

## Arrow functions and `this`

- Concise or block body as appropriate. Use a concise body only if the return value is used;
  otherwise a block, or `void`: `p.then((v) => void console.log(v))`.
- Declarations and function expressions must not use `this` unless they exist to rebind it.
- *Prefer* arrows over `bind`, `goog.bind` or `const self = this`.
- *Avoid* passing a named function as a callback unless both signatures are known to be stable
  (optional parameters bite: `.map(parseSomething)`). Forward arguments:
  `.map((n) => format(n))`.
- Classes *should not* usually have arrow-function properties. Code *should* call instance methods
  through an arrow (`(x) => this.listener(x)`) and *should not* pass method references around.
  Use judgement, e.g. template bindings.
- Event handlers: arrows *may* be used when no uninstall is needed. If it must be uninstalled, an
  arrow-function property is the right way (stable, bound reference). Never `.bind()` in the call
  that installs a listener: it cannot be removed.

## Parameters

- Optional parameters *may* have defaults. Initialisers must have no observable side effects and
  *should* be simple; do not default to shared mutable state.
- Use defaults sparingly. *Prefer* a destructured object when there are more than a few optional
  parameters with no natural order.
- Use rest parameters, not `arguments`; never name anything `arguments`.
- Use spread, not `Function.prototype.apply`.

## `this`

Only in constructors and methods, in functions that declare a `this` type, or in arrows defined
where `this` is allowed. Never for the global object, `eval` context, event targets, or needless
`call()`/`apply()`.

## Literals and coercion

- Single quotes. A string containing `'` *may* use double quotes.
- No backslash line continuations. Concatenate, or keep one long string where splitting would
  hurt searching.
- Use template literals rather than complex concatenation. Multi-line ones need not follow the
  indentation.
- Numbers: `0x`, `0o`, `0b` in lower case; no other leading zero.
- *May* coerce with `String()`, `Boolean()` (no `new`), template literals or `!!`. Concatenating
  to make a string is discouraged.
- Enum values (including unions containing them) are never converted to boolean, explicitly or
  implicitly; compare: `level !== Level.NONE`.
- To numbers: use `Number()` and check the result (`NaN`, non-finite). No unary `+`, no
  `parseFloat`. `parseInt` only for a non-decimal radix, after checking every character, then
  check `NaN`.
- No `!!` in `if`, `for`, `while` conditions. Other types may be tested implicitly or compared
  (`if (arr.length)` and `if (arr.length > 0)` are both fine).

## Control flow

- Braced blocks for all control statements, the first statement on its own line. Exception: an
  `if` that fits on one line *may* omit them.
- *Prefer* not to assign inside a condition; when intended, double the parentheses:
  `while ((x = next())) {}`.
- *Prefer* `for...of` over arrays (`.entries()` for the index). `forEach` and counted `for` are
  allowed.
- `for...in` only on dict-style objects, never arrays; `hasOwnProperty` *should* filter it.
  *Prefer* `for...of` with `Object.keys/values/entries`.
- Omit optional grouping parentheses only when author and reviewer agree nothing could be
  misread. No unnecessary parentheses around the whole operand of `delete`, `typeof`, `void`,
  `return`, `throw`, `case`, `in`, `of`, `yield`.

## Errors

- *Should* use exceptions for exceptional cases, with custom `Error` subclasses where `Error` is
  not enough. *Prefer* throwing over error out-parameters or `{error}` returns.
- `new Error()`, never `Error()`.
- Throw or reject only `Error` instances, including in `Promise.reject` and `abort(reason)`.
  `abort()` with no argument is fine; a bare `Promise.reject()` is not.
- In `catch (e: unknown)`, *should* assume `e` is an `Error` (assert it). No defensive handling of
  other types unless the API is conclusively known to throw them; then a comment *should* say
  where they come from.
- An intentionally empty `catch` carries a comment saying why. (In tests, use `assertThrows`
  rather than `fail()` inside `try`.)
- `cause` must be an `Error`: `new Error('...', {cause: e})`. A catch variable may be passed
  without a type check. Do not pass the error as the options object
  (`new Error('...', e)`): it type-checks and is almost certainly a bug.

## Switch and equality

- Every `switch` has a `default` group, last, even if empty.
- Each non-empty group ends with `break`, `return` or `throw`; only empty groups fall through.
- `===` and `!==`. Exception: `== null` / `!= null` *may* be used to match `null` and `undefined`.

## Assertions

- `x as T` and `y!` check nothing at run time: *should not* be used without an obvious or explicit
  reason. Prefer a real check (`instanceof`, a truthiness test).
- When asserting anyway, *should* comment why it is safe; the comment *may* be skipped when
  obvious.
- `as` syntax only, never `<T>x`.
- A double assertion goes through `unknown`, not `any` or `{}`.
- Type object literals with `: Foo`, not `as Foo`, so misspelt or renamed fields are caught.

## try blocks

Keep them small if readability allows, so it is clear what can throw. Exception: wrapping a whole
loop is fine where a `try` inside it would cost performance.

## Decorators

- Do not define new decorators; use only framework ones (Angular, Polymer).
- A decorator immediately precedes what it decorates, with no blank line; on a field it *may*
  share the line.

## Banned features

- `new String/Boolean/Number`.
- Relying on automatic semicolon insertion: end every statement with `;`.
- `const enum` (use `enum`).
- `debugger` in production code.
- `with`.
- `eval` and `Function(...string)` (except code loaders).
- Non-standard features: deprecated or removed ones, proposals not in the current ECMA-262,
  unfinished web standards, transpiler extensions. Projects targeting one runtime (Node, Chrome,
  Electron) may use its APIs; take care with proprietary, browser-specific ones and consider a
  library that abstracts them.
- Modifying built-ins (also avoid libraries that do). No new globals unless unavoidable.
