# Naming and types

From the [guide](https://google.github.io/styleguide/tsguide.html), restated. An unmarked
statement is *must*.

## Contents

Identifiers · Casing · Constants and aliases · Inference and exported API · null and undefined ·
Object shapes · Arrays, maps, mapped types · any, {}, tuples, wrappers, generics

## Identifiers

- ASCII letters, digits, underscores (constants and structured test names) and, rarely, `$`.
- Names *should not* repeat what the type says: no `_` prefix or suffix on private members, no
  `opt_`, no `IFoo` / `FooInterface` unless idiomatic there. Name an interface for why it exists
  (`TodoItemStorage`).
- A `$` suffix on Observables is a team choice; *should* be consistent within a project.
  Otherwise `$` *should not* be used unless a framework requires it.
- Descriptive and clear to a new reader: no ambiguous or project-only abbreviations, no deleted
  letters (`cstmrId`), no Hungarian notation. Exception: names in scope for 10 lines or fewer,
  including parameters outside the exported API, *may* be short.
- Acronyms are words: `loadHttpUrl`, `customerId`; platform names (`XMLHttpRequest`) stay.

## Casing

| Style | For (*should* follow) |
|---|---|
| `UpperCamelCase` | class, interface, type, enum, decorator, type parameter, TSX component functions, JSXElement type parameters |
| `lowerCamelCase` | variable, parameter, function, method, property, module alias |
| `CONSTANT_CASE` | global constants, including enum values |

- `#ident` is never used.
- Type parameters *may* be `T` or `UpperCamelCase`.
- xUnit-style test names *may* use `_`: `testX_whenY_doesZ()`.
- A leading `_` marks a required but unused identifier; a meaningful name after it is encouraged,
  though a bare `_` is allowed.
  Do not use it for trailing unused parameters, omit them (methods meant to be overridden may
  keep them). No trailing `_`.
- Files are `snake_case`, namespace imports `lowerCamelCase`:
  `import * as fooBar from './foo_bar';`. Exceptions: `$` for jQuery, `THREE` for three.js.
- Overriding, implementing or contextually typed members copy the original name. The casing rules
  bind the original declaration, unless an external contract dictates the name; then suppress the
  lint there with a reason. Consider fixing the original.

## Constants and aliases

- `CONSTANT_CASE` means "do not modify"; *may* be used even if not deeply frozen, and for
  `static readonly` class members.
- Only module-level symbols, statics of module-level classes and values of module-level enums
  *may* use it. Anything that can be created more than once (a local, a static of a class nested
  in a function) is `lowerCamelCase`, except aliases.
- An arrow function implementing an interface *may* be `lowerCamelCase`.
- A local alias keeps the source's name and casing; declare it `const`, or `readonly` as a field.

## Inference and exported API

- *May* rely on inference, except in the exported API.
- Leave out trivially inferred types (unexported values initialised with a string, number or
  boolean literal) and redundant generics (`const x: Set<string> = new Set<string>()`). Prefer
  `new Set<string>()` locally; exports need the annotation:
  `export const y: Set<string> = new Set();`.
- Keep right-hand type arguments when inference from the arguments would give the wrong type:
  `new BehaviorSubject<string|null>(null)`.
- Annotations *can* help readability of complex expressions; the reviewer decides.
- **Exported API** (exports, non-`private` members of exported classes, and declarations their
  types refer to) carries the annotations `isolatedDeclarations` requires, whether or not it is
  on. Literals are inferred; interpolated templates, regexps, `new`, calls, references and most
  returns (including `void`) are not.
- Elsewhere return types are the author's choice; reviewers *may* ask; projects *may* require.

## null and undefined

- Either may mean "absent"; follow the context (`Map.get` gives `undefined`, DOM often `null`).
- A type alias must not include `|null` or `|undefined`; add it where the alias is used. *Should*
  deal with absent values close to where they arise.

## Object shapes

- Types are structural. State the type where the value is declared (`const foo: Foo = {...}`), so
  errors appear there rather than at a distant use.
- Define structural types with interfaces, not classes.
- Use an `interface`, not a type alias of an object literal type. Aliases remain for primitives,
  unions, tuples and other types.

## Arrays, maps, mapped types

- Simple element types (letters, digits, dots): `T[]`, `readonly T[]`, `T[][]`. Anything more
  complex: `Array<{...}>`, `Array<string|number>`, `ReadonlyArray<string[]>`. Apply at each level.
- Index signatures name the key: `{[userName: string]: number}`. Consider `Map`/`Set` instead.
  `Record<K, V>` is for statically known keys.
- Mapped and conditional types *may* be used, but use the simplest construct that works; some
  repetition is often cheaper. `interface FoodPreferences {...}` plus `extends` can beat
  `Pick<User, ...>` (readability, IDE rename, find references).

## `any`, `{}`, tuples, wrappers, generics

- Consider not using `any`. Instead use a specific type (interface, inline object, alias,
  generic), use `unknown` and narrow it, or suppress the lint with a documented reason (e.g. a
  partial mock in a test).
- *Should not* use `{}` in most cases. Use `unknown` for opaque values, `Record<string, T>` for
  dictionaries, `object` for any non-primitive.
- Instead of a `Pair` interface use a tuple; often named properties are clearer (an inline type
  such as `{host: string, port: number}` will do).
- *Should not* ever use the types `String`, `Boolean`, `Number` (use lower case) or `Object` (use
  `{}` for anything non-nullish, `object` to exclude primitives too). Never `new` a wrapper.
- *Avoid* creating APIs with return-type-only generics; when calling an existing one, always give
  the type argument.
