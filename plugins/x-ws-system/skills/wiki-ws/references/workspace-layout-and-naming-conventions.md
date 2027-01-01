# Workspace layout and naming conventions

A workspace's directory layout is a contract: once a path's meaning is documented, every script, skill and habit can rely on it without re-deriving intent each time.

## Key ideas

- A single table mapping each top-level directory to its purpose is cheaper to keep correct than letting the meaning live only in people's heads or scattered comments — it is the one place a new convention gets proposed and reviewed.
- Naming that encodes a fact (a date prefix, a `<repo>--<branch>` pattern, a `-work` suffix for sensitive material) lets tooling and humans both sort, filter and reason about files without opening them.
- A layout works best when every path answers "is this generated, cached, or authored" at a glance; mixing the three in one directory is what makes `rm -rf` dangerous enough to need its own safety rules.
- Conventions should be enforceable, not just documented: a layout-check script that flags an item which doesn't fit the table catches drift before it calcifies into "well, that's just how it is."
- A convention for company- or project-specific material (a dedicated suffix, a gitignore pattern) lets general tooling and specific data share one workspace without either leaking into the other.

## How to apply

1. Keep one table, in the workspace's own top-level conventions document, mapping each top-level path to what belongs there and what does not.
2. Pick a small number of naming patterns (date-prefixed, dated-and-suffixed, generated-vs-authored) and apply them everywhere rather than inventing a new one per directory.
3. Write or extend a layout-check script that walks the tree and flags anything that isn't accounted for in the table, run it periodically or in CI.
4. When sensitive or non-shareable material must live alongside general tooling, give it its own consistent naming pattern and have version control ignore it by pattern, not by hand-maintained exceptions.
5. Treat "ask before adding a new top-level item" as a rule the tooling itself follows, not just a note to humans.

## Watch out for

- Letting a directory accrete multiple meanings over time ("it's mostly scratch, but also where I keep that one important file") — split it before the ambiguity causes a bad deletion.
- A naming convention that only humans remember and no script checks: it decays the first time someone is in a hurry.
- Adding top-level directories ad hoc instead of asking whether an existing one already fits, which is how layouts sprawl into something no table can describe cleanly.

## Related

- [repo-cache-and-mirroring-strategy](repo-cache-and-mirroring-strategy.md)
- [docs-as-code-progress-and-decisions-logs](docs-as-code-progress-and-decisions-logs.md)
- [profile-driven-config-for-reusable-tooling](profile-driven-config-for-reusable-tooling.md)

## Sources

- The Pragmatic Programmer, David Thomas and Andrew Hunt (Addison-Wesley, 20th anniversary ed.) — on treating a project's own structure and conventions as a designed artifact rather than an accident, and on automating what would otherwise be remembered by habit.
- Kief Morris, *Infrastructure as Code* (2nd ed., O'Reilly) — the broader discipline of making a system's structure declared and checkable rather than tribal knowledge.

_Created using Anthropic Claude._
