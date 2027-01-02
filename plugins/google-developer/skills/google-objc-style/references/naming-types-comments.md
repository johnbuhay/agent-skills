# Naming, types and comments

From the Google Objective-C Style Guide, restated.

## Contents

- [Principles](#principles)
- [Naming](#naming)
- [Types and declarations](#types-and-declarations)
- [Comments](#comments)
- [Object ownership](#object-ownership)

## Principles

- Optimize for the reader. Leave a hint where code does something surprising.
- Be consistent. Where options exist, one is better than a mix.
- Be consistent with Apple SDKs. Use language features that solve the problem, though some idioms
  are flawed or assume too much and may be restricted or banned.
- A rule must be worth remembering.

## Naming

**General.** As descriptive as reasonable; horizontal space does not matter. Follow standard
Objective-C naming. No non-standard abbreviations or acronyms (`numberOfErrors`, not `nerr`).
Acronyms and initialisms are all capitals, even at the start (`URL`, `ID`, `TIFF`). C functions and
typedefs are capitalized and camel case as suits the surrounding code.

**Inclusive language** in names and comments: avoid terms such as master/slave,
blacklist/whitelist or redline. Gender-neutral unless referring to a specific person; "it" for
non-people.

**File names** match the class they implement, including case, following the project's convention.

| Extension | Content |
|---|---|
| `.h` | C, C++ or Objective-C header |
| `.m` | Objective-C implementation |
| `.mm` | Objective-C++ implementation |
| `.cc` | Pure C++ implementation |
| `.c` | C implementation |

Files shared across projects or used in a large project need a clearly unique name, usually with
the prefix. Category files name the extended class: `NSString+GTMParsing.h`.

**Prefixes.** Classes, protocols, global functions and global constants should generally have one:
a capital followed by capitals or digits. Apple reserves two-letter prefixes, so use three or more.

**Classes, categories, protocols** are UpperCamelCase. Prefixes are required for classes and
protocols shared between applications, recommended otherwise.

**Categories.** The category name carries a prefix marking the project (or general use). One space
before the parenthesis. Methods take the lowercase prefix and an underscore.

```objc
@interface UIViewController (GTMCrashReporting)
- (nullable NSData *)gtm_encodedState;
@end
```

If the extended class is not shared with other projects, both prefixes may be omitted.

**Methods and parameters** are lowerCamelCase with acronym capitals kept
(`+URLWithString:(NSString *)URLString`).

- A method should read like a sentence if possible. Use "with", "from", "to" in later parts only when needed
  for meaning.
- Name a method that returns an attribute after it: `height`, not `calculateHeight` or
  `theDelegate`. No `get` prefix.
- A boolean adjective property drops `is`; the getter keeps it:
  `@property(nonatomic, getter=isGlorious) BOOL glorious;`
- Dot notation for property names only (`object.glorious`, not `object.isGlorious`). Methods that
  are not properties use brackets (`[frogs reverseObjectEnumerator]`).
- These rules are for Objective-C methods; C++ methods follow the C++ guide.

**Functions** are UpperCamelCase (`AddTableEntry`). Non-static functions should have a prefix,
because there are no namespaces.

**Variables** are lowerCamelCase. Readers should be able to infer the type from the name, without
Hungarian notation for things like `int` or pointer. File-scope and global variables (not
constants) should be rare and start with `g`. Ivars start with `_`. Projects using Google's older
trailing underscore may continue; keep one convention within each class.

**Constants** (const globals, statics, `#define`) use mixed case.

- Global and file-scope constants have an appropriate prefix. With external linkage, typically
  `ClassNameConstantName` or `ClassNameEnumName`.
- Enum values extend the typedef name, for Swift interoperability:
  `typedef NS_ENUM(int32_t, DisplayTinge) { DisplayTingeGreen = 1, DisplayTingeBlue = 2 };`
- A lowercase `k` may stand alone as a prefix for static-storage constants inside implementation
  files. The old `k` + project prefix for public constants is no longer recommended.

## Types and declarations

**Forward declarations:** avoid unless needed to break a circular dependency between types in the
same module. They hinder importing headers into Swift and can hide renames. Import the header.

**Order in `@interface`:** properties, class methods (convenience constructors first),
initializers, instance methods.

**Local variables:** narrowest practical scope, close to use, initialized in the declaration.
Efficiency sometimes justifies declaring outside the narrowest scope; still initialize in the
declaration. ARC sets strong and weak object pointers to `nil`, so an
explicit `nil` is not needed for those; `__unsafe_unretained` and CoreFoundation pointers are not
initialized. When in doubt, initialize.

**Static variables:** file-scope declarations not needed elsewhere are `static` (or in an
anonymous namespace in Objective-C++). Never declare them in `.h` files.

**Unsigned integers:** avoid except to match system interfaces; do math in signed types. Flags and
bitmasks may be unsigned, though `NS_OPTIONS` or `NS_ENUM` is often better.

```objc
for (NSInteger i = (NSInteger)array.count - 1; i >= 0; --i) { }  // Unsigned i never ends.
```

**Variable-size types** (`long`, `NSInteger`, `NSUInteger`, `CGFloat`) differ between 32- and
64-bit builds. Use them for system interfaces; avoid them where exact size matters, such as protos
(`int64_t value = proto.longValue;`). File and buffer sizes often exceed 32 bits: use `int64_t`.

**`CGFloat` constants** may omit the `f` suffix, as Google's iOS projects target 64-bit only. Teams
may keep `f` for consistency with old code until they migrate everything. Do not mix the two.

## Comments

The best code documents itself, but comments are essential. Write them for the next contributor,
with proper punctuation, spelling and grammar, as readable prose. End-of-line comments may be less
formal; be consistent.

**File comments** are optional. A file may have, in order, licence boilerplate (if needed) and a
description (if needed). After significant changes to a file with an author line, consider deleting
the line.

**Declaration comments.** Every non-trivial interface, public or private, says what it is for and
how it fits. Document classes, properties, ivars, functions, categories, protocols and enums.

- Each method documents function, arguments, return value, thread or queue assumptions and side
  effects. Public ones in the header; non-trivial private ones just above the method.
- Descriptive, not imperative ("Opens the file").
- State thread-use assumptions; if instances are shared between threads, document the rules and
  invariants with care.
- Document sentinel values such as `nullptr` or `-1`.
- Usage goes in declaration comments, implementation detail with the implementation.
- Doxygen style is encouraged (Xcode renders it); use commands consistently.
- "See comment at top of file" is acceptable, but have some comment.
- Test classes and test methods may go uncommented if a comment would add nothing to the name.
  Comment test utilities and helpers.

**Implementation comments** explain tricky, subtle or complicated code, and where useful the
approaches considered or dropped. At least 2 spaces before an end-of-line comment; aligning
consecutive ones can help.

**Symbols in comments:** where ambiguous, use backticks or vertical bars rather than quotation
marks or bare words; in Doxygen prefer `@c name`. Not needed when the symbol is self-evident.

## Object ownership

For objects ARC does not manage, make ownership as explicit as possible when it departs from common
idiom.

**Manual reference counting:** `NSObject` ivars are presumed retained; otherwise comment them as
weak or declare them `__weak`. Exception: on Mac, `@IBOutlet` ivars are presumed not retained.
Pointers to Core Foundation, C++ and other non-Objective-C objects should always be commented as
strong or weak, and need explicit memory management even under ARC.

```objc
CWackyCPPClass *_wacky;  // Strong.
CFDictionaryRef _dict;   // Strong.
```

**ARC:** ownership is explicit; no extra comments needed for automatically retained objects.

_Created using Anthropic Claude._
