# C features, Cocoa features and patterns

From the Google Objective-C Style Guide, restated.

## Contents

- [C language features](#c-language-features)
- [Initializers and class layout](#initializers-and-class-layout)
- [API, imports and accessors](#api-imports-and-accessors)
- [Mutability and collections](#mutability-and-collections)
- [Errors, nil and nullability](#errors-nil-and-nullability)
- [BOOL](#bool)
- [Cocoa patterns and Objective-C++](#cocoa-patterns-and-objective-c)

## C language features

**Macros:** avoid, especially where a `const`, enum, Xcode snippet or C function works; use only
when nothing else does.

- Unique name; `#undef` after use if practical.
- `SHOUTY_SNAKE_CASE`; function-like macros may be named like C functions
  (`kIsExperimentalBuild` is wrong). Do not define macros that appear to be C or Objective-C
  keywords (`unless(X)`).
- Avoid unbalanced constructs, introducing scope, or obscuring block captures.
- Avoid macros that generate public API (classes, properties, methods) in headers, method
  implementations, or variables used outside the macro.
- Conditionally compiled assertion and debug-log macros are acceptable.

**`nullptr` vs `NULL`:** prefer `nullptr` for pointers other than Objective-C object and class
pointers. Without C23 support, use `NULL`.

**Nonstandard extensions** (for example statement expressions `({ ... })`) are not allowed unless
listed here:

- `__typeof__`: allowed where naming the type would not help the reader, and preferred to
  `typeof`. Good: `__weak __typeof__(self) weakSelf = self;`. Avoid: `__typeof__(data) copy = ...`.
- `__auto_type`: only for local variables of block or function-pointer type; avoid it if a typedef
  already exists for the type.
- `__attribute__`: approved, as Apple's APIs use it.
- `A ?: B`: approved.

## Initializers and class layout

**Designated initializers:** identify them clearly, preferably with `NS_DESIGNATED_INITIALIZER`,
otherwise in a comment. Prefer a single one unless there is a compelling reason.

- A subclass with a new designated initializer overrides all the superclass's, so inherited
  initializers route through it. Convenience initializers call a designated one.
- To refuse an inherited initializer (compelling reason only), mark it `NS_UNAVAILABLE`; that
  discourages but does not fully prevent invalid use.

**Placement:** overridden `NSObject` methods go at the top of `@implementation`: all `init...`
methods together (overrides or not), then others such as `copyWithZone:`, `dealloc`,
`description`, `isEqual:`, `hash`. Convenience factory methods may come first.

**Initialization:** do not set ivars to `0` or `nil` in `init`; allocation already does.

**Ivars in headers:** ivars usually live in the implementation or come from properties. In a
header they are `@protected` or `@private`.

**Empty braces:** omit `{ }` on interfaces, class extensions and implementations with no ivars.

**`+new`:** do not call it or override it; use `alloc` and `init`.

**Messaging self in `init` and `dealloc`:** avoid when possible, because a subclass override may
see state that is not yet initialized or already torn down. That includes accessors: assign and
release ivars directly whenever practical. Be wary of shared setup helpers, which can be
overridden and hide that they run during init. Subclasses of UIKit, AppKit and other base classes
often need inherited properties during init; use judgement.

```objc
- (instancetype)init {
  self = [super init];
  if (self) {
    _bar = 23;  // Not self.bar = 23.
  }
  return self;
}
```

## API, imports and accessors

**Keep the public API small.** No "kitchen sink" classes. Publish only methods consumers should
call, including overrides of parent methods. Private methods are not truly private, so give them
fairly unique names to avoid accidental override.

**Import or include:** `#import` for Objective-C and Objective-C++ headers, `#include` for C and
C++ headers, which include each other with `#include` and provide `#define` guards.

**Order:** related header; operating system headers; language library headers; then groups for
other dependencies. One blank line between non-empty groups, alphabetical within each. Paths
relative to the source root. For a test, the related header is the one under test.

**Umbrella headers:** import `<Foundation/Foundation.h>` (or `@import UIKit;`), not individual
system headers. Use `#import` or `@import`, not `#include`, for Objective-C frameworks.

**Redundant property access:** if a value will not change and is used repeatedly, including a
chain like `foo.bar.baz`, put it in a local. Each access is a message send plus retain/release,
which the compiler cannot remove; it costs speed and binary size.

## Mutability and collections

**Returning a mutable as immutable** is fine when ownership transfers (a locally built
`NSMutableArray` returned as `NSArray`, or a freshly built proto); no copy needed. Callers treat
it as the declared type.

**Passing a mutable argument** needs no `copy` if it will not change during the call. The callee
takes its own snapshot if it keeps it.

**Keeping one** does need care: initializers and setters `copy` (or `mutableCopy`) types with
mutable variants.

- Declare such properties `copy`. It affects only the synthesized setter, not getters or direct
  ivar access, so custom accessors must copy too.
- A getter for a mutable ivar returns what the declared immutable type promises:
  `return [_currentContent copy];`
- All Objective-C protos are mutable: typically copy unless ownership clearly transfers, in setters and
  getters.
- Copy before asynchronous dispatch: blocks retain captured objects, they do not copy them.
- No need for types without mutable variants (`NSURL`, `NSNumber`, `NSDate`, `UIColor`).

**Lightweight generics:** every `NSArray`, `NSDictionary` and `NSSet` reference declares element
types (Xcode 7 or newer). Use the most descriptive common class or protocol; if nothing is known,
say `NSArray<id> *`. A typedef can tame a long type.

## Errors, nil and nullability

**Exceptions:** do not `@throw`; deliver errors with error objects. Be ready to catch what
third-party or OS calls throw. `@try`, `@catch`, `@finally` are allowed when required to use such
code; document exactly which methods you expect to throw. Google builds with `-fobjc-exceptions`,
mainly for `@synchronized`.

**`nil` checks:** none just to protect a message send; messaging `nil` returns nil, zero or zeroed
structs. This covers `nil` as receiver only; a method may not accept a `nil` argument. C and C++
pointers and block pointers still need a check: dereferencing or calling a null one crashes.

**Nullability:** `NS_ASSUME_NONNULL_BEGIN/END` regions and explicit annotations are both accepted.
In methods and properties prefer `nonnull`, `nullable` (and `null_resettable` where apt); elsewhere
prefer `_Nonnull`, `_Nullable` over `__nonnull`, `__nullable`. The compiler checks only some cases,
so do not assume a `nonnull` pointer is non-null, and avoid deliberately violating annotations.

## BOOL

On some platforms `BOOL` is `signed char`, so it can hold values besides `YES` and `NO`, and
conversion keeps only the low byte.

- Never cast or convert a count, pointer or bit-mask result to `BOOL`. Convert with a comparison
  or a conditional: `return (traits & NSFontBoldTrait) ? YES : NO;`,
  `return string != nil;`, `return items.count > 0;`
- `BOOL`, `_Bool` and `bool` interchange safely. Use `BOOL` in Objective-C method signatures.
- `&&`, `||`, `!` on `BOOL` give safe values.
- Do not compare with `YES` (`if (great)`, not `if (great == YES)`).
- Do not compare `BOOL` values with comparison operators; true values may differ. Use
  `!a != !b` to detect a change, and logical rather than bitwise operators.
- `NSNumber` booleans are `@YES` and `@NO`. Avoid boxed expressions for them, even `@(YES)`, and
  do not put a conditional inside a box (`@(x ? YES : NO)`); write `x ? @YES : @NO`.

## Cocoa patterns and Objective-C++

**Delegates, targets, block pointers** should not be retained where that would make a cycle.

- Release a delegate or target as soon as it will clearly not be messaged again; with no clear
  time, hold it only weakly.
- The guide says block pointers cannot be held weakly: use blocks for callbacks only where you can
  release them explicitly once called or unneeded; otherwise use a weak delegate or target.

**Objective-C++:** follow the language of the function you are writing. In `@implementation`, use
Objective-C naming; in a C++ class method, C++ naming. Outside class implementations, be
consistent within the file. Projects may use 80 columns to match the C++ guide.

_Created using Anthropic Claude._
