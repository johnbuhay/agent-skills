# Make versus task runners

Make is a dependency-graph build tool that happens to run shell; a task runner (Just, Task, npm scripts) is a command list that happens to share Make's `name: recipe` shape, and conflating them produces a Makefile full of phony targets and no real build graph.

## Key ideas

- Make's actual job is deciding whether a target is stale by comparing file timestamps against its prerequisites, then running only the recipes whose outputs are out of date. If nothing in a project is actually a file built from other files, this graph is pure overhead.
- A task runner (Just, Task, `package.json` scripts, `tox`/`nox` for Python) has no file-staleness model: every invocation runs the named commands, full stop. That is simpler to reason about and usually what people actually want from `make lint` or `make test`.
- Make earns its place when there is a real build graph: compiled artifacts, generated code, documentation built from source, container images — anything where re-running work that is already up to date wastes real time.
- A hybrid is common and reasonable: Make for genuine build-graph work (`bin/app: *.go`), a thin wrapper or task runner for pure command sequences, or `.PHONY` targets in the same Makefile used deliberately as a command list when a team already has Make everywhere and doesn't want a second tool.
- Newer task runners (Just in particular) fix several Make footguns outright: no silent tab/space ambiguity, saner string handling, built-in `--list`. They cost nothing to add but do add a second tool and a second thing to teach.

## How to apply

1. Before writing a new target, ask whether its output is a file. If yes, model it as a real Make rule with prerequisites. If no (it's a command, a check, a deploy step), it's a `.PHONY` target or task-runner entry, not a build rule.
2. If every target in a Makefile is already `.PHONY`, that project has no build graph, and a task runner would serve it with less to explain.
3. Don't migrate an existing working Makefile just because a task runner is newer; migrate it when the Makefile is actively causing an incident (timestamp bugs, cross-platform `sh` differences) that a task runner would not have.
4. In a polyglot repo, prefer one task runner at the top level that calls into each language's own native tooling (`go test`, `pytest`, `cargo test`) rather than reimplementing per-language logic in Make or the task runner itself.

## Watch out for

- Treating `.PHONY` everywhere as "doing it wrong." It's a legitimate, common use of Make as a command list; the mistake is not realizing you've made that choice, so you never get Make's actual staleness benefits anywhere.
- Introducing a second tool (task runner) alongside an existing Makefile without deciding which owns which jobs — now there are two places to look for "how do I run tests."
- Assuming a task runner is always simpler. For a real multi-stage build graph (object files, link steps, generated code), reimplementing Make's dependency tracking by hand in a task runner's script section is more code, not less.

## Related

- [make-purpose-and-interface](make-purpose-and-interface.md)
- [make-targets-and-the-file-system](make-targets-and-the-file-system.md)
- [declarative-config-as-code](declarative-config-as-code.md)

## Sources

- GNU Make Manual — <https://www.gnu.org/software/make/manual/html_node/index.html>
- Just (command runner) documentation — <https://just.systems/man/en/>
- "Your Makefiles are Wrong," Davis Hansson — <https://tech.davis-hansson.com/p/make/>

_Created using Anthropic Claude._
