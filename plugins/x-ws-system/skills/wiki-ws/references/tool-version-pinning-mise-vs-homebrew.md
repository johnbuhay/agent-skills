# Tool version pinning: mise versus Homebrew

Two different jobs get confused under "installing tools": pinning an exact, project-relevant version of a CLI or language runtime (mise's job) versus keeping a general-purpose package and its system dependencies up to date on a single machine (Homebrew's job).

## Key ideas

- A version manager like mise reads a pinned version from a checked-in config file and activates it per-shell or per-directory, so the same `terraform` or `go` command resolves to the same version on every machine that reads that file — Homebrew has no equivalent per-project pinning model.
- Homebrew tracks "latest stable for this machine" by default; that is the right model for system utilities and GUI casks that have no meaningful per-project version, and the wrong model for anything a reproducible pipeline depends on.
- A tool belongs in mise when its exact version affects correctness or output (compilers, IaC tools, linters whose rules change between versions); it belongs in Homebrew when it's effectively version-independent for the work at hand (a terminal multiplexer, a general CLI utility, most casks).
- Keeping both inventories as tracked, checked-in files (a Brewfile, a mise config) rather than as ad hoc installed state turns "what's on this machine" into something a diff can show, and something a new machine can reproduce.
- A symlinked global config pointing at the project's pinned file (rather than two separate files to keep in sync by hand) removes an entire class of "which one wins" bugs when both a global and local version exist.

## How to apply

1. For any new tool, ask whether a wrong version silently produces different output or behavior; if yes, pin it with the version manager, not Homebrew.
2. Keep the Homebrew manifest and the version-manager config each generated or maintained by one script, not hand-edited inconsistently across machines.
3. When a tool moves from "any version is fine" to "the version matters" (a linter whose rule set changed and broke CI), migrate it into the pinned config rather than leaving it to Homebrew's auto-update.
4. Document, in one place, the rule used to decide where a given tool goes, so the next addition is a lookup, not a fresh debate.

## Watch out for

- Pinning everything in the version manager "to be safe," which just means reproducing Homebrew's maintenance burden without Homebrew's broader package ecosystem and without reversing any actual problem.
- Letting Homebrew auto-update a tool that a pinned config also manages; whichever one wins unpredictably reintroduces exactly the version drift pinning was meant to prevent.
- Forgetting that a version manager's shims only resolve correctly inside a shell or directory the tool is activated for; a script invoked from somewhere that never sourced the activation hook silently falls back to whatever is on `PATH`.

## Related

- [profile-driven-config-for-reusable-tooling](profile-driven-config-for-reusable-tooling.md)
- [cli-tool-repair-and-python-venv-hygiene](cli-tool-repair-and-python-venv-hygiene.md)
- [dry-run-first-and-safe-automation](dry-run-first-and-safe-automation.md)

## Sources

- *The Twelve-Factor App*, Adam Wiggins et al. (open methodology, not a copyrighted book in the restricted sense; cited for the "explicit, declared dependencies" factor that pinning tooling is one layer below application dependency pinning) — <https://12factor.net/>
- Kief Morris, *Infrastructure as Code* (2nd ed., O'Reilly) — the broader argument that anything whose version affects a reproducible outcome belongs in a declared, versioned definition rather than ambient machine state.

_Created using Anthropic Claude._
