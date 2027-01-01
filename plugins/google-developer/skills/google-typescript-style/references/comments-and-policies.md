# Toolchain, comments, policies

From the [guide](https://google.github.io/styleguide/tsguide.html), restated. An unmarked
statement is *must*.

## Contents

Toolchain · Comments · JSDoc form and tags · What to document · Decorators · Consistency ·
Deprecation · Generated code · Rule goals

## Toolchain

- All files pass type checking with the standard toolchain.
- No `@ts-ignore`, `@ts-expect-error` or `@ts-nocheck`. Unit tests *may* use
  `@ts-expect-error`, but generally *should not*: it hides every error on the line. Consider a
  cast with a comment, or a documented lint suppression, instead.
- Obey applicable conformance rules (at Google: [tsetse](https://tsetse.info),
  [tsec](https://github.com/google/tsec)), e.g. against new globals, `eval`, `innerHTML`.

## Comments

- `/** JSDoc */` for what users of the code should read; `//` for implementation notes.
- Multi-line implementation comments are several `//` lines, not `/* */`, indented with the code.
- No boxes drawn with asterisks or other characters.

## JSDoc form and tags

- Multi-line: `/**`, ` * ` lines, ` */`. Short: `/** One line. */`; if it wraps, use the
  multi-line form. JSDoc must be well formed (tools parse it).
- It is Markdown (HTML *may* be used when needed): write real lists, or lines run together.
- Only a subset of tags is used. Most go on their own line at its start; never combine
  (`@param left @param right`).
- Wrapped block tags are indented four spaces. Aligning under the description *may* be done but
  is discouraged. Do not indent wrapped `@desc` or `@fileoverview` text.
- No types in `@param` / `@return`, and no `@implements`, `@enum`, `@private`, `@override` where
  the keyword already says it.

## What to document

- Document all top-level exports. Exception: symbols exported only for tooling, such as
  `@NgModule` classes.
- Do not just restate names. *Should* document any property or method, exported or not, whose
  purpose is not obvious (reviewer's judgement).
- Class comments *should* say how and when to use the class, and what to watch out for. The
  constructor's description may be omitted.
- Methods and functions: start with a third-person verb phrase ("Sends the request"). Method,
  parameter and return descriptions may be omitted when obvious.
- `@param` / `@return` only where they add information.
- Document parameter properties with `@param` on the constructor.
- Call sites: parameter-name comments *should* be used when the method name and value do not make
  the meaning clear; consider first taking an options object. Form:
  `f(x, /* shouldRender= */ true)`. An existing `true /* shouldRender */` style may be kept within
  its file.

## Decorators

JSDoc goes before the decorator, never between it and the declaration.

## Consistency

- Unsettled questions: follow the file, then consider the directory.
- New files use Google style, whatever their neighbours do.
- Adding to a non-conforming file: reformatting first is recommended. If not done, new code
  *should* match the file but must not break the guide.
- Existing code need not all be updated, but a file with significant changes is expected to
  conform. Keep opportunistic style changes out of a focused change.

## Deprecation

Mark with `@deprecated`, including clear, simple directions for fixing call sites.

## Generated code

Mostly exempt. Identifiers referenced from hand-written code follow the naming rules, but may
contain underscores.

## Rule goals

The default for a new style rule is to leave it out and decide locally. A rule is justified to
avoid patterns known to cause problems (especially for newcomers), keep irrelevant variation
consistent, keep code maintainable long term (autoformatting, one set of compiler flags, strict
dependencies, tests), and keep reviewers on quality; an automatable rule is a good sign.
