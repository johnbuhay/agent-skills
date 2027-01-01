# Today (2026-12-24)

**Nothing in this file is a rule from the Google guide.** It covers what has changed around the
guide and where the guide is wrong or dated. Versions come from the npm registry on 2026-12-24.

## Contents

Versions · TypeScript 6 and 7 · Linting and formatting · Where current tools and the guide
collide · Errors in the guide · Dated advice

## Versions

| Package | Latest | Note |
|---|---|---|
| `typescript` | 7.1.2 (2026-12-17) | 6.0.3 is the last 6.x seen |
| `@typescript/typescript6` | 6.0.2 | 6.0 API and `tsc6` beside 7 |
| `typescript-eslint` | 8.77.0 | peer: `typescript >=4.8.4 <6.1.0`, ESLint 8.57, 9 or 10 |
| `eslint` | 10.17.0 | 9.39.5 is the maintenance line |
| `prettier` | 3.10.3 | 4.0 is still alpha |
| `gts` | 7.0.0 (published 2025-12) | uses ESLint 9 |
| `tsec` | 0.2.10 | |
| `tslint` | 6.1.3 | deprecated; replaced by ESLint |

## TypeScript 6 and 7

Sources: announcements for
[6.0](https://devblogs.microsoft.com/typescript/announcing-typescript-6-0/),
[7.0](https://devblogs.microsoft.com/typescript/announcing-typescript-7-0/) and
[7.1](https://devblogs.microsoft.com/typescript/announcing-typescript-7-1/). Check them before a
migration.

- **6.0 (2026-03)** changed defaults: `strict: true`, `module: esnext`, `target: es2025`,
  `types: []` (list `node` and the like yourself), `rootDir` the tsconfig directory,
  `noUncheckedSideEffectImports: true`.
- Deprecated in 6.0, errors in 7.0: `target: es5`, `moduleResolution: node10`, `baseUrl`,
  `esModuleInterop: false`, `module Foo {}`, import `asserts`. `amd`/`umd`/`system` modules,
  `outFile` and `classic` resolution are gone.
- Effect on the guide: rooted import paths (`root/path/to/file`) that relied on `baseUrl` now need
  `paths` or `#` subpath imports. With interop always on, a CommonJS module that exports a
  function needs a default import, which the guide allows for external code.
- **7.0 (2026-07)** is the native Go compiler and shipped without a programmatic API.
  **7.1 (2026-12)** adds a new, different API.
- Tools built on the old API, typescript-eslint included, still need TypeScript 6. The 7.0
  announcement's recipe: alias `typescript` to `@typescript/typescript6` and `@typescript/native`
  to `typescript@7`. typescript-eslint has an experimental 7.1 backend
  (`projectService.EXPERIMENTAL_backend`); do not treat it as supported. Track
  [issue 10940](https://github.com/typescript-eslint/typescript-eslint/issues/10940).

## Linting and formatting

- [gts](https://github.com/google/gts) is Google's packaged setup, but it is **not** an
  implementation of this guide. Its rules are mostly ESLint and typescript-eslint recommended
  sets plus a few; it does not ban default exports, `const enum` or `public`, and turns off
  `no-non-null-assertion`. `gts init` pins TypeScript `^5.6.3`; its `typescript >=5` peer range
  would let 7.x in, which its typescript-eslint dependency rejects. Its tsconfig targets ES2022
  with `module: commonjs`.
- Prettier settings in gts: single quotes, no bracket spacing (`{Foo}`), trailing commas, no
  parentheses on single arrow parameters. The guide recommends those parentheses without
  requiring them; [the asset](../assets/.prettierrc.json) keeps Prettier's default (`always`).
  The guide states no line length or indent width.
- [assets/eslint.config.mjs](../assets/eslint.config.mjs) maps more of the guide to rules. Rule
  names were checked against ESLint 10.17.0 and typescript-eslint 8.77.0 sources; the file has
  not been run. Install `eslint @eslint/js typescript-eslint eslint-config-prettier prettier
  typescript@~6.0`.
- Not covered by that config, so check in review: exported-API annotations (turn on
  `isolatedDeclarations` with `declaration`), enum-to-boolean coercion, `this` use, container
  classes, JSDoc rules (`eslint-plugin-jsdoc`), most naming rules
  (`@typescript-eslint/naming-convention`).

## Where current tools and the guide collide

- **Node type stripping** ([docs](https://nodejs.org/api/typescript.html)): Node runs `.ts`
  directly but rejects `enum`, parameter properties, runtime `namespace` and decorators, needs
  `.ts` import extensions and `import type`, and ignores `tsconfig` `paths`. The guide asks for
  parameter properties and `enum`. If the project runs source on Node, enable
  `erasableSyntaxOnly` and `verbatimModuleSyntax`, drop those two constructs, and record it as a
  departure.
- **`verbatimModuleSyntax`** makes `import type` effectively required, where the guide says *may*.
- **`no-prototype-builtins`** (ESLint recommended) flags the guide's `obj.hasOwnProperty(k)`. Use
  `Object.hasOwn(obj, k)` (ES2022).

## Errors in the guide

Compiler claims marked (tsc) were checked with TypeScript 5.9.3, not 6 or 7.

- "Non-empty groups must not fall through (enforced by the compiler)": only with
  `noFallthroughCasesInSwitch`, which `strict` does not include (tsc).
- The listener example uses `'onbeforeunload'`; the event is `'beforeunload'`, so the handler
  never fires. Browsers may also ignore `confirm()` during unload.
- Constructor spacing examples use `ctorParam` and `myField` without `this.`; the shared-default
  example does the same with `defaultPaths`.
- The static-dispatch example assigns `MyClass.staticField`, which is never declared (tsc).
- The "interfaces, not classes" counter-example types `b` as `number` and assigns a string.
- The first `cause` example silently swallows anything that is not an `Error`.
- `{}`: one section says it *should not* be used for most cases; "Wrapper types" recommends it in
  place of `Object`. Read the second as the narrow case. That section also says "Google3 code".
- The same primitive wrappers are "must not instantiate" in one place and the types "should not"
  be used in another; these are different rules, instantiation versus annotation.
- Links to "optimization compatibility" sections are dead (removed from the public version).
- Examples break the guide's own rules: double quotes (`console.log("A")`), missing semicolons,
  and a wrapping example using `exports.method = function`.
- "Never include a leading zero" taken literally forbids `0.5`.
- Typos: `CONST_CASE` for `CONSTANT_CASE`; "inxUnit".
- `using _cleanupFoo = foo()` appears as good code, yet Explicit Resource Management is slated for
  ECMAScript 2027 ([TC39](https://github.com/tc39/proposals/blob/main/finished-proposals.md)),
  so the "current ECMA-262 only" rule excludes it for now.

## Dated advice

- **`#private`**: the reason given (cost of downlevelling, nothing below ES2015) has largely gone:
  `es5` output was removed in TypeScript 7, and ES2022+ targets emit `#` natively. The rule
  still stands in the guide.
- **Decorators**: TypeScript 5.0 added standard decorators, distinct from
  `experimentalDecorators`. Frameworks differ; follow the framework's setting. Polymer's own
  README points new projects to Lit.
- **Parameter property in field initialiser**: already an error with `useDefineForClassFields`
  (default for ES2022+) (TS2729, tsc).
- **`tslint:disable` comments** in examples: use `// eslint-disable-next-line <rule> -- reason`.
- **`for...in` filtering**: prefer `Object.hasOwn` or `Object.entries`.
