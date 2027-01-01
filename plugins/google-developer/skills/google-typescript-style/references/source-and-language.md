# Source files and core language

From the [guide](https://google.github.io/styleguide/tsguide.html), restated. Words in italics
give strength; an unmarked statement is *must*. Notes on where the guide is wrong or dated are in
[today.md](today.md). Language features the guide does not discuss *may* be used.

## Contents

Source files · Imports · Exports · Type imports and modules · Variables · Arrays · Objects ·
Classes

## Source files

- UTF-8.
- The only whitespace character, besides line terminators, is the ASCII space; escape any other
  inside strings.
- Use `\' \" \\ \b \f \n \r \t \v` rather than the numeric equivalent. No legacy octal escapes.
- Other non-ASCII: write the character (`'μs'`). Non-printable characters *may* be escaped, with a
  comment: `'\ufeff' + content; // byte order mark`.
- Order, with exactly one blank line between the parts present: copyright (in JSDoc, if needed);
  `@fileoverview` JSDoc or other file-level tags; imports; implementation.
- `@fileoverview` is optional (*may* describe content, uses, dependencies); wrapped lines are not
  indented.

## Imports

| Form | Use for |
|---|---|
| `import * as foo from '...'` (namespace) | TypeScript imports |
| `import {Thing} from '...'` (named) | TypeScript imports |
| `import Thing from '...'` (default) | Only external code that requires it |
| `import '...'` (side effect) | Only libraries loaded for side effects, e.g. custom elements |

- Import other TypeScript by path: relative, or rooted at the base directory. *Should* be relative
  within one logical project, so it can move. Consider limiting `../../../` chains.
- *Prefer* named imports for symbols used often or with clear names (`describe`, `it`).
- *Prefer* namespace imports when using many symbols from a large API
  (`tableView.Item` instead of a long list of `as` aliases).
- Exception: Apps JSPB protos use named imports, however long the line.
- *Should* fix name collisions with a namespace import or by renaming the exports. *May* rename on
  import if needed: collisions, generated names, unclear names (`from as observableFrom`).

## Exports

- Named exports everywhere. No default exports: they have no canonical name, and a wrong default
  import does not fail.
- Export only what is used outside the module; keep the surface small. A type that appears in the
  exported API *should* itself be exported.
- No `export let`. If outsiders need a changing value, *should* export a getter function. For a
  conditional export, decide first, then `export const`; exports are final once the module body
  has run.
- No container classes used only as a namespace (`class C { static FOO = 1; static bar() {} }`).
  Export constants and functions; the file is the namespace.

## Type imports and modules

- *May* use `import type {Foo}` or `import {type Foo, Bar}` when a symbol is only a type; use
  ordinary imports for values. For a forced load, `import '...'`.
- Re-export types with `export type {X} from './foo'`. It does not guarantee that nobody imports
  the value by another path; split the symbols if that matters.
- No `import('./foo').Foo` in type annotations; use `import type`.
- Use ES module syntax. No `namespace Foo {}` or `module Foo {}` (*may* only when needed to
  interface with external third-party code), no `/// <reference path>`, no
  `import x = require(...)`. Separate files are the namespacing.

## Variables

- `const` by default, `let` if reassigned, never `var`.
- No use before declaration.
- One variable per declaration (`let a = 1, b = 2;` is not used).

## Arrays

- No `Array()` constructor, with or without `new`. Use literals, or
  `Array.from<number>({length: 5}).fill(0)` for a sized array.
- No non-numeric properties (other than `length`); use a `Map` or object.
- Destructuring is allowed; a final rest element *may* be used, with no space after `...`; unused
  elements *should* be omitted (`const [, b, , d] = arr;`).
- Do not export destructured bindings (`export const [a, b] = ...`).
- An optional destructured array parameter defaults to `[]`, with element defaults on the left:
  `function f([a = 4, b = 2] = [])`, not `([a, b] = [4, 2])`.
- Tip: for parameters and returns, object destructuring is preferable where possible.

## Objects

- No `Object` constructor; use `{}` literals.
- No unfiltered `for...in` (it walks the prototype chain). Filter with `hasOwnProperty`, or use
  `for...of` over `Object.keys` / `values` / `entries`.
- Spread makes a shallow copy; later keys win. *Avoid* spreading things whose prototype is not
  `Object.prototype` (class instances, classes, functions, arrays into objects).
- Computed keys are allowed and count as quoted keys (do not mix with unquoted), unless the key is
  a symbol.
- Destructured parameters: one level of unquoted shorthand properties only; no nesting or computed
  keys. Defaults go on the left (`{str = 'd'}: Options = {}`), never in the default object, and an
  optional destructured object defaults to `{}`.
- Do not export destructured bindings.

## Classes

### Declarations and methods

- No `;` after a class declaration; a statement containing a class expression does end in `;`.
- Blank lines just inside the class braces: neither encouraged nor discouraged.
- No `;` between methods. Methods *should* be separated from surrounding code by one blank line,
  and the constructor *should* have one above and below.
- `toString` *may* be overridden but must always succeed, with no visible side effects.
- Do not keep a member only used during construction (including injected services or state used
  only by constructor helpers); use locals and plain constructor parameters.

### Static members

- *Prefer* module-level functions to private static methods, where readability allows.
- *Should not* rely on dynamic dispatch of statics: call them on the defining class. *Should not*
  call them through a variable that may hold a subclass constructor (if done, the method must be
  `@nocollapse`). Must not call them on a subclass that does not define them.
- No `this` in a static context.

### Constructors

- Always `new Foo()`, with parentheses.
- An empty or pass-through constructor is unnecessary. *Should not* omit one that has parameter properties,
  visibility modifiers or parameter decorators, even with an empty body.

### Fields

- No `#private` fields; use TypeScript visibility.
- `readonly` on anything never reassigned outside the constructor (deep immutability not needed).
- Use parameter properties instead of copying a constructor argument into a field; document them
  with `@param`.
- Under `isolatedDeclarations`, some optional parameter properties of exported classes must say
  `|undefined`, even private ones (`opts?: Options|undefined`; `name?: string` is fine).
- Initialise at the declaration when nothing from the constructor is needed.
- *Should* not use a parameter property from a field initialiser (it becomes a compile error);
  assign in the constructor instead.
- Tip: do not add or remove properties after construction; initialise optional ones to
  `undefined`.

### Visibility and accessors

- Limit visibility as far as possible. Consider turning private methods into unexported functions,
  and private state into an unexported class.
- Never write `public`, except on a non-readonly public parameter property
  (`constructor(public baz: Baz)`).
- A property used outside the class's lexical scope is not `private`; use `protected` or `public`.
  Exception: Angular properties used only from the template may be `private`.
- No `obj['foo']` to get round visibility.
- Accessors *may* be used. A getter must be pure: consistent, no side effects.
- A field hidden behind an accessor *may* carry a whole word such as `wrapped` or `internal`; go
  through the accessor where possible. At least one accessor must do something; a pass-through
  pair should just be a public (perhaps `readonly`) field.
- No accessors via `Object.defineProperty`.

### Computed properties and prototypes

- Computed class members only with symbol keys; no quoted or non-symbol computed keys. Logically
  iterable classes *should* define `[Symbol.iterator]`; otherwise use `Symbol` sparingly. Tip:
  other built-in symbols are not polyfilled by the compiler.
- Do not manipulate `prototype` directly; no mixins, no changes to built-in prototypes.
  Exception: framework code (Polymer, Angular) may need prototypes.
