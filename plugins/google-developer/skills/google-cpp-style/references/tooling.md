# Tooling (not from Google)

The guide itself only asks for cpplint and accepts `clang-format` Google style. Versions are the
latest releases on 2026-12-24. Commands and the files in `assets/` are untested.

| Tool | Version | Job | Install |
|---|---|---|---|
| [clang-format](https://clang.llvm.org/docs/ClangFormatStyleOptions.html) | 23.1.8 | Format | PyPI `clang-format`, or an LLVM release |
| [clang-tidy](https://clang.llvm.org/extra/clang-tidy/) | 23.1.8 | Static checks | PyPI `clang-tidy`, or an LLVM release |
| [cpplint](https://github.com/cpplint/cpplint) | 2.0.2 | Style checks (community-maintained) | PyPI `cpplint` |
| [include-what-you-use](https://github.com/include-what-you-use/include-what-you-use) | 0.27 | Include hygiene | match it to your Clang version |
| [GoogleTest](https://github.com/google/googletest) | 1.18.0 | Tests | build system dependency |

Pin versions in CI: output changes between releases.

```bash
git ls-files '*.cc' '*.h' | xargs clang-format --dry-run --Werror
clang-tidy -p build src/*.cc          # needs compile_commands.json
cpplint --recursive src include
cmake -S . -B build -DCMAKE_EXPORT_COMPILE_COMMANDS=ON -DCMAKE_CXX_STANDARD=20 \
  -DCMAKE_CXX_EXTENSIONS=OFF -DCMAKE_CXX_FLAGS='-Wall -Wextra -Werror'
cmake -S . -B build-asan -DCMAKE_CXX_STANDARD=20 -DCMAKE_CXX_EXTENSIONS=OFF \
  -DCMAKE_CXX_FLAGS='-fsanitize=address,undefined -g'
```

- clang-format's Google style regroups includes, but puts other libraries' `.h` files and project
  headers in one group; add `IncludeCategories` to separate them as the guide asks.
- `cpplint` derives header guard names from the repository root; use `--root` when the source root
  differs. It flags `<filesystem>`, `<ratio>`, `<cfenv>`.
- Run ThreadSanitizer as a separate build from AddressSanitizer.
- No tool here checks naming intent, ownership design or comment quality; review those.

_Created using Anthropic Claude._
