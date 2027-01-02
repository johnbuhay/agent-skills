# Headers and scoping

From the Google C++ Style Guide, restated.

## Contents

- [C++ version](#c-version)
- [Headers](#headers)
- [Includes](#includes)
- [Namespaces](#namespaces)
- [Internal linkage and free functions](#internal-linkage-and-free-functions)
- [Local variables](#local-variables)
- [Static and global variables](#static-and-global-variables)
- [thread_local](#thread_local)

## C++ version

- Target C++20; do not use C++23 features. The target will keep advancing.
- No non-standard extensions.
- Consider portability to your other environments before using C++17 or C++20 features.

## Headers

- Generally each `.cc` has a `.h`; unit tests and small files holding only `main()` are common
  exceptions.
- A header compiles on its own: it has guards and includes what it needs.
- Files meant to be included at odd places, which may lack guards or prerequisites, end in `.inc`.
  Use them sparingly.
- Templates and inline functions that clients instantiate are defined in the header or in files it
  includes. Separate `-inl.h` files are no longer allowed. A template whose instantiations are all
  in one `.cc` (explicit, or only visible there) may stay in that `.cc`.
- Every header has a guard named from the full path: `<PROJECT>_<PATH>_<FILE>_H_`, for example
  `FOO_BAR_BAZ_H_`, closed with `#endif  // FOO_BAR_BAZ_H_`.
- Include what you use: include a header that properly provides each symbol you refer to, and for
  no other reason. Do not rely on transitive includes, including those of the related header.
- Avoid forward declarations. Never forward declare entities your project does not own. For your
  own, first make the header cheap or speed up its compilation; use a forward declaration only if
  judgment says it is the better fix for a slowdown. They hide dependencies, can break when the
  owner changes an API, are undefined behaviour for `std::`, and can silently change overload
  resolution (a hidden base/derived relationship makes `f(x)` pick `f(void*)`).
- Define a function at its public declaration only if it is short (about 10 lines or fewer). Longer
  bodies go in the `.cc` unless performance or technical reasons require the header.
- A definition that must be in a header need not be public: put it in a `private:` section, an
  `internal` namespace, or below `// Implementation details only below here`.
- Header definitions must be ODR-safe: `inline`, or implicitly so (function template, or defined in
  the class body at first declaration). This applies to variables too.

## Includes

Order, each non-empty group separated by one blank line, alphabetical within a group:

1. Related header (`dir2/foo2.h` for `dir/foo.cc` or `dir/foo_test.cc`).
2. C system headers, and other angle-bracket headers ending `.h` (`<unistd.h>`, `<Python.h>`).
3. C++ standard library headers (`<string>`).
4. Other libraries' `.h` files.
5. Your project's `.h` files.

- Project headers are named from the source root, without `.` or `..`: `#include "base/logging.h"`.
- Angle brackets only where the library requires them: C and C++ standard headers, POSIX, Linux and
  Windows system headers, and rare third-party cases.
- `<stddef.h>` or `<cstddef>` are both acceptable; follow existing code.
- Conditional, system-specific includes may go after the others. Keep such code small and local.
- Older code that is out of order should be fixed when convenient.

## Namespaces

- With few exceptions, code goes in a namespace with a unique name based on the project and
  possibly its path.
- The namespace wraps the whole file after includes, flag definitions and declarations, and forward
  declarations from other namespaces. Close with `}  // namespace name`.
- Never `using namespace foo;`. Do not use inline namespaces.
- Declare nothing in `std`, including forward declarations; it is undefined behaviour.
- No namespace aliases at namespace scope in headers, except in namespaces explicitly marked
  internal, because they become public API. Aliases inside functions and in `.cc` files are fine,
  with appropriate names.
- Name not-for-users parts `internal`. Give each library a distinct one (`gshoe::internal_widget`)
  to avoid collisions; do not use another project's internal names.
- `namespace a::b {` is preferred in new code, not required.
- Protocol message code is namespaced with the `.proto` `package` specifier.

## Internal linkage and free functions

- In `.cc` files, give everything not used elsewhere internal linkage (unnamed namespace or
  `static`). Never do either in `.h` files. Close with `}  // namespace`.
- Prefer non-member functions in a namespace; use completely global functions rarely.
- Do not create a class only to group static members. Good reasons for static members include
  policy classes or traits, giving type semantics to a representation, or closing an interface.
- Non-member functions should not depend on external variables. If used only in one `.cc`, give
  them internal linkage.

## Local variables

- Declare in the narrowest scope, near first use, and initialize in the declaration:
  `int i = f();`, `std::vector<int> v = {1, 2};`.
- Variables for `if`, `while` and `for` normally go in the statement:
  `while (const char* p = strchr(str, '/')) str = p + 1;`.
- Exception: an object with constructor and destructor work may be cheaper declared outside a loop.

## Static and global variables

- Static-storage objects (globals, static members, function `static`) are forbidden unless
  trivially destructible. Rule of thumb: the declaration on its own could be `constexpr`.
- References are not objects, so the destruction rule does not apply to them; the initialization
  rule does. `static T& t = *new T;` in a function is allowed.
- Constant initialization is always allowed; mark it `constexpr` or `constinit`. Presume any
  unmarked non-local static is dynamically initialized and review it carefully.
- Dynamic initialization of non-local variables is discouraged and generally forbidden. Allowed
  only if nothing depends on its order relative to other initializations (`int p = getpid();` when
  no other static uses `p`).
- Dynamic initialization of function-local statics is allowed and common.
- Patterns:
  - Named strings: `constexpr` `string_view`, `char` array or pointer to a literal.
  - Fixed maps and sets: not the dynamic standard containers (non-trivial destructors). Consider
    arrays of trivial types with linear or binary search (`absl/algorithm/container.h` helps).
  - Smart pointers are forbidden as statics. One simple option is a plain pointer to an object never
    deleted.
  - Own types: trivial destructor and `constexpr` constructor.
  - Last resort: `static const auto& impl = *new T(args...);` in a function.

## thread_local

- Prefer `thread_local` over other ways of defining thread-local data.
- At class or namespace scope it must be initialized with a true compile-time constant, enforced
  with `constinit` (rarely `constexpr`).
- Function-scope `thread_local` has no initialization problem; a function returning a reference to
  one simulates a class or namespace one with complex initialization.
- All forms risk use-after-free at thread exit if a destructor touches another `thread_local`.
  Prefer trivial types or types that run no user code on destruction.

_Created using Anthropic Claude._
