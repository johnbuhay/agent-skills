# Today's practice (not from Google)

None of this is in the Google guide. Label it as such in reviews.

## Contents

- [Versions checked](#versions-checked)
- [Errors and dated points in the guide](#errors-and-dated-points-in-the-guide)
- [Tooling](#tooling)
- [Language and SDK features to know](#language-and-sdk-features-to-know)

## Versions checked

Checked on 2026-12-24:

- Xcode 27.3 (27C47), with Swift 6.4 and the 27.3 SDKs; needs macOS Tahoe 26.6 or later
  ([release notes](https://developer.apple.com/documentation/xcode-release-notes/xcode-27_3-release-notes)).
- LLVM/Clang 23.1.8 upstream
  ([releases](https://github.com/llvm/llvm-project/releases)). Apple's Clang has its own version
  numbers and feature set; check `clang --version` on the build machine.

## Errors and dated points in the guide

| Guide text | Problem | Use instead |
|---|---|---|
| Forward declaration example: `@property(weak) FooDelegate *delegate;` | `FooDelegate` is a protocol, not a class | `id<FooDelegate> delegate` |
| Ownership example: `CFDictionaryRef *_dict;` | `CFDictionaryRef` is already a pointer | `CFDictionaryRef _dict;` |
| Ownership example: a property `doohickey` (`NSString *`) with an ivar `AnObjcObject *_doohickey` | The synthesized ivar has the same name and a different type | Give them one type, or different names |
| `BOOL` examples: `[self stringValue].count` | A string has `length`, not `count` (the boxing examples use `length`) | `.length` |
| First example: `_bar = [bar copy];` with `bar` not declared `copy` | Initializer and property semantics disagree | Declare `copy`, or do not copy |
| `GTMGetDefaultTimeZone();` | Before C23, empty parentheses declare unspecified parameters; Clang has `-Wstrict-prototypes` | `(void)` |
| `BOOL` is `signed char` on watchOS among others | Apple's [`objc.h`](https://github.com/apple-oss-distributions/objc4/blob/main/runtime/objc.h) and Clang make it `bool` on watch hardware and Apple silicon; Intel macOS remains `signed char`, and the header's fallback (no compiler macro) treats macOS and Mac Catalyst as `signed char` | Keep following the `BOOL` rules; code is often shared |
| "Block pointers cannot be retained weakly" | Under ARC, block pointers are retainable object pointers and `__weak` applies to them ([ARC specification](https://clang.llvm.org/docs/AutomaticReferenceCounting.html)); a weak reference does not keep the block alive | Do not store a callback weakly; follow the guide's advice to release it, or use a weak delegate |
| Google iOS projects are 64-bit only, so `CGFloat` is `double` | watchOS `arm64_32` has 32-bit pointers, `NSInteger` and `CGFloat` | Check every target before relying on widths |

Some linked Apple documents are in the retired documentation archive and are no longer updated.
`nullptr` needs C23: check the project's C language standard before introducing it.

## Tooling

- **clang-format:** `BasedOnStyle: Google` has Objective-C settings (100 columns, pointer
  alignment derived from the file, include blocks preserved), as in
  [Format.cpp](https://github.com/llvm/llvm-project/blob/main/clang/lib/Format/Format.cpp).
  See [assets/.clang-format](../assets/.clang-format). Format changed lines with
  `git clang-format`. `// clang-format off` and `on` protect a block; `NOLINT` does not.
- **clang-tidy:** `google-objc-avoid-nsobject-new`, `google-objc-avoid-throwing-exception`,
  `google-objc-function-naming`, `google-objc-global-variable-declaration`, plus the `objc-*`
  checks. It needs compile flags (a compilation database) and honours `NOLINT`.
  [assets/.clang-tidy](../assets/.clang-tidy).
- **Warnings** worth enabling (names from Clang's
  [diagnostics reference](https://clang.llvm.org/docs/DiagnosticsReference.html)):
  `-Wobjc-signed-char-bool`, `-Wnullability-completeness`, `-Wnullable-to-nonnull-conversion`,
  `-Wobjc-missing-super-calls`, `-Wobjc-designated-initializers`, `-Warc-repeated-use-of-weak`,
  `-Wimplicit-retain-self`, `-Wstrict-prototypes`, `-Wcompletion-handler`. Adopt them gradually.
- **Analysis and tests:** `xcodebuild analyze` (Clang Static Analyzer), the address, thread and
  undefined-behaviour sanitizers, and XCTest.

## Language and SDK features to know

- ARC is the normal choice for new code. A `__weak` local of `self`, re-bound to a strong local
  inside the block, is the usual way to break a block retain cycle.
- [`objc_direct`](https://clang.llvm.org/docs/AttributeReference.html) methods skip dynamic
  dispatch: faster and smaller, but no override, swizzling or protocol conformance.
  `objc_subclassing_restricted` and `objc_requires_super` state intent the compiler checks.
- Swift interoperability (from Apple SDK headers, not re-checked here): nullability on every
  header, `NS_SWIFT_NAME`, `NS_REFINED_FOR_SWIFT`, `NS_ERROR_ENUM`, `NS_CLOSED_ENUM` only for
  enums that will never gain cases, and `NS_SWIFT_SENDABLE` or `NS_SWIFT_UI_ACTOR` for
  concurrency. Lightweight generics are erased at run time.

_Created using Anthropic Claude._
