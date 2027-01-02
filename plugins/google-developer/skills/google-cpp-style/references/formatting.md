# Formatting and exceptions

From the Google C++ Style Guide, restated. Output of `clang-format` with Google style is acceptable
even where it differs slightly.

## Contents

- [Lines, characters, indentation](#lines-characters-indentation)
- [Functions and calls](#functions-and-calls)
- [Initializer lists](#initializer-lists)
- [Statements](#statements)
- [Pointers, booleans, returns, initialization](#pointers-booleans-returns-initialization)
- [Preprocessor, classes, namespaces](#preprocessor-classes-namespaces)
- [Whitespace](#whitespace)
- [Exceptions to the rules](#exceptions-to-the-rules)

## Lines, characters, indentation

- At most 80 characters. Exceptions: comments that cannot reasonably split (commands, long URLs);
  string literals that cannot wrap (URIs, embedded languages, significant newlines), which outside
  tests go at namespace scope near the top, disabling clang-format if needed; `#include`; header
  guards; using-declarations; clang-format Google output.
- Non-ASCII is rare and UTF-8. Do not hard-code user-facing text. Escapes such as `"\uFEFF"` are
  fine for clarity. Avoid the `u8` prefix; no `char16_t`, `char32_t`, or `wchar_t` (except Windows
  API).
- Spaces only, indent 2.
- Floating literals have a radix point with digits both sides (`1.0f`, `1248.0e6`, not `1.f`).
  Initializing a float from an exactly representable integer literal is fine.

## Functions and calls

- Return type on the name's line. If parameters do not fit, align them with the first, or break
  after `(` with 4-space indent. If the type and name do not fit, break between them, unindented.
- No space before `(` or inside parentheses; `(` stays with the name; `{` ends the last line, after
  a space; `}` on its own line or with `{`. Defaults: indent 2, wrapped parameters 4.
- Parameter names may be omitted only if unused; if the meaning is not obvious, comment it out:
  `void Circle::Rotate(double /*radians*/) {}`.
- Attributes and attribute macros come first: `[[nodiscard]] bool IsOk();`.
- Lambdas format like functions; capture lists like lists; `[&x]` without space. Short lambdas may
  be inline arguments.
- Calls: one line, or wrap aligned with the first argument, or all on following lines indented 4.
  Use as few lines as is readable. Name confusing expressions in variables or give one its own
  line with a comment. Structured layouts (a matrix) are fine.
- Braced init lists format like calls (a list with no name acts as a zero-length name).

## Initializer lists

- One line, or wrap before the colon indented 4; if several lines, one member per line, aligned.

## Statements

- Single spaces between keyword, condition and block; none inside parentheses (rarely, spaced
  consistently); space after `;` in `for`; `else` on the closing brace's line.
- Use braces. Discouraged historic exception: omit braces or inner line breaks if the whole
  statement fits on one line, or two lines without braces. Never for `if ... else` or
  `do ... while`. Some projects require braces always.
- `case` blocks may or may not use braces; `case` indented 2, body 4.
- Empty loop body: `{}` or `continue`, never a lone `;`.

## Pointers, booleans, returns, initialization

- No space around `.` or `->`, or after unary `*`/`&`. In types, `*`/`&` attaches to the type:
  `char* c`, `const std::string& s`.
- Several variables in one declaration are allowed, never with `*` or `&`.
- Long boolean expressions break consistently (operator usually at line end; line start allowed).
  Use `&&`, `~`, not `and`, `compl`.
- Parentheses in `return` only where you would use them in `x = expr;`.
- `=`, `()` or `{}` all allowed. Non-empty braces prefer `initializer_list` constructors
  (`v{100, 1}` is two elements, `v(100, 1)` a hundred); braces forbid narrowing.

## Preprocessor, classes, namespaces

- `#` directives start at column 1, even inside indented code (spaces after `#` allowed).
- Base class on the class line if it fits; `public:`, `protected:`, `private:` indented 1, preceded
  by a blank line except the first (optional in small classes), none after.
- Namespace contents are not indented.

## Whitespace

- No trailing whitespace; remove it only on lines you change or in a separate cleanup.
- Two spaces before trailing `//`; space before `{`; none before `;`.
- Braced-list inner spaces optional but symmetric; `Foo(int b) : Bar(), baz_(b) {}`;
  `{ baz_ = 0; }` spaced inside.
- Space after `if`, `while`, `switch`, `for`; around range-for `:`; none before a case colon, one
  after it if code follows.
- Spaces around assignment and usually binary operators (may drop around factors: `w*x + y/z`);
  none for unary operators; none inside `<>`.
- Blank lines sparingly, as paragraph breaks; not at the start or end of blocks. Within a statement,
  usually break only for line length or to attach a comment to part of it.

## Exceptions to the rules

- The rules are mandatory, with these exceptions.
- Non-conforming code: follow local style; ask the owner if unsure.
- Windows: the guide applies. No Hungarian notation; `.cc`; Windows types (`DWORD`, `TCHAR`) are
  fine at API calls, but stay close to the C++ types (`const TCHAR*`, not `LPCTSTR`); MSVC at `/W3`
  or higher with warnings as errors; guards, not `#pragma once`; no extensions unless necessary
  (`__declspec(dllimport/dllexport)` only via macros).
- Windows may break: multiple implementation inheritance for COM and ATL/WTL; exceptions enabled
  only so ATL or the STL compile (define `_ATL_NO_EXCEPTIONS`; write no exception handling);
  precompiled headers included with `/FI`, not named in sources except `precompile.cc`; `resource.h`
  need not conform.

_Created using Anthropic Claude._
