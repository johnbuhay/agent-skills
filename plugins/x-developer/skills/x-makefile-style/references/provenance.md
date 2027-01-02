# Provenance

Google publishes no Makefile style guide. Read 2026-12-24 unless noted.

| Basis | Source | What was taken |
|---|---|---|
| Method | https://google.github.io/styleguide/shellguide.html | Precedence and local consistency; keep shell small |
| Method | https://bazel.build/build/style-guide | Readable build files over removing all repetition; machine formatting. Written for Bazel, not Make |
| GNU | https://www.gnu.org/software/make/manual/html_node/Phony-Targets.html | Phony targets, recursion pitfalls |
| GNU | https://www.gnu.org/software/make/manual/html_node/Automatic-Variables.html | Automatic variables |
| GNU | https://www.gnu.org/prep/standards/html_node/Command-Variables.html | Program and option variables |
| GNU | https://www.gnu.org/prep/standards/html_node/Standard-Targets.html | Target names, default goal |
| GNU | https://www.gnu.org/prep/standards/html_node/DESTDIR.html | Staged installs |
| GNU | https://www.gnu.org/prep/standards/html_node/Makefile-Basics.html | Shell, suffixes, `PATH` |
| POSIX | https://pubs.opengroup.org/onlinepubs/9799919799/utilities/make.html | Portable behaviour, `.POSIX`, `.PHONY` |
| Practice | https://make.mad-scientist.net/papers/rules-of-makefiles/ | `$@`, order-only directories |
| Practice | https://tech.davis-hansson.com/p/make/ | Stamp files, strict shell (needs newer Make) |
| Tools | checkmake and mbake READMEs | Tool descriptions only |

## Tested on GNU Make 3.81, macOS

The template's targets (with stand-in build and test scripts), `.SHELLFLAGS` and `.ONESHELL`
being ignored, `.RECIPEPREFIX` failing, per-line shells, a file shadowing a task,
`.DELETE_ON_ERROR`, repeated expansion with `=`, order-only directories, environment and
command-line precedence, the circular-dependency clash, the `clean`/`build` race, the `-n`, `-p`,
`-B` and `--debug=b` flags and the two-target rule.

## Not verified

- Behaviour on GNU Make 4.x, BSD make, Linux or Windows.
- `-d` and `+` behaviour in tools.md, and `install`/`DESTDIR` advice:
  not run.
- Several GNU manual pages (variable flavours, errors, special targets, parallel execution, one
  shell) could not be fetched; related rules rest on the tests above or on general knowledge.

## House choices

`help` as default goal, thin recipes with script files, the `## ` help convention and the safety
rules for `clean` and remote changes are judgement calls, not requirements of any source.

_Created using Anthropic Claude._
