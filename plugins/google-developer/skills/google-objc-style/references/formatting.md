# Spacing and formatting

From the Google Objective-C Style Guide, restated.

## Contents

- [Basics](#basics)
- [Method declarations](#method-declarations)
- [Functions](#functions)
- [Conditionals, loops and expressions](#conditionals-loops-and-expressions)
- [Method invocations and function calls](#method-invocations-and-function-calls)
- [Exceptions, length and blank lines](#exceptions-length-and-blank-lines)
- [Style exceptions](#style-exceptions)

## Basics

Spaces only, 2 per indent level; set the editor to emit spaces and trim trailing ones. Maximum
100 columns.

## Method declarations

One space between `-` or `+` and the return type. Otherwise no spaces in the parameter list except
between parameters. Space before `*` is optional; match the file.

If it does not fit on one line: one parameter per line, continuation lines indented at least 4,
colons aligned. If aligning on the first line's colon would leave less than 4 spaces, align only
the later lines. If a parameter after a colon would pass the limit, wrap it, indented at least 4.

```objc
- (void)shortKeyword:(GTMFoo *)theFoo
            longerKeyword:(NSRect)theRect
    someEvenLongerKeyword:(float)theInterval
                    error:(NSError **)theError {
}
```

## Functions

Prefer return type, name and all parameters on one line; wrap as for calls.

- `(` stays with the name; no space before it or inside the parentheses.
- If return type and name do not fit, break between them without indenting the name.
- `{` ends the last line of the declaration, after a space; `}` is on its own line or on the same
  line as `{`.
- Align parameters if possible; wrapped parameters indent 4; bodies indent 2.

## Conditionals, loops and expressions

- A space after `if`, `while`, `for`, `switch` and around comparison operators.
- Braces may be omitted when the whole statement fits on one line: `if (x) Foo();`. A body on the
  next line needs braces.
- With `else`, both branches have braces, and `else` follows `}` on the same line.
- Comment intentional fall-through (`// Falls through.`), unless the case has no code.
- Spaces around binary operators and assignment, none after unary ones, none inside parentheses.
  Factors may be tight: `v = w*x + y/z;`

## Method invocations and function calls

Invocations are formatted like declarations; follow the file where styles differ. Either all
arguments on one line, or one per line with colons aligned. Never mix (some lines with two), and
never align keywords instead of colons. With a short first keyword, indent later lines at least 4
and keep colons aligned. Calls with several inline blocks may left-align parameter names at 4.

Function calls put as many arguments per line as fit, unless clarity or per-argument comments call
for shorter lines. Continuation lines align with `(` or indent 4. Use named locals to shorten calls
and reduce nesting.

## Exceptions, length and blank lines

If exceptions must be used (see the language file): `} @catch (NSException *ex) {` and
`} @finally {` on the closing-brace line, with a space before `{`.

Prefer short, focused functions. There is no hard limit; past about 40 lines, consider splitting
without harming the structure, including when updating old code.

Use blank lines sparingly: none just inside function braces; one or two between functions and
logical groups.

## Style exceptions

Mark a line that intentionally breaks these rules with `// NOLINT` at its end, or
`// NOLINTNEXTLINE` on the line before, with one space after `//`. Useful for generated code or
constructs that cannot be styled; readers and tools understand it.

_Created using Anthropic Claude._
