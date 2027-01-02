# CLI tool repair and Python venv hygiene

A pipx-installed CLI tool points its shebang at a specific Python interpreter path at install time; when a package manager upgrades or removes that interpreter later, every tool installed against it breaks the same way, all at once, for a reason that has nothing to do with the tool itself.

## Key ideas

- Each pipx-managed tool gets its own isolated virtual environment, which is the whole point (no cross-tool dependency conflicts) but also means each one independently hardcodes a path to the Python binary that created it.
- The failure signature is distinctive and mechanical: a "bad interpreter" or "no such file" error pointing at a venv's own `bin/python`, not at the tool's actual logic — recognizing that signature immediately rules out the tool's own code as the cause.
- Because every affected tool shares the same root cause, a single upgrade event (a package manager bumping its default Python) can take out several unrelated CLIs simultaneously; treating them as separate incidents wastes time re-diagnosing the same problem repeatedly.
- The fix is almost always reinstalling or recreating the venv against a currently-valid interpreter, not patching the shebang by hand — a hand patch works until the next upgrade reproduces the exact same break.
- Pinning the Python version pipx itself uses (through a version manager) prevents the class of break entirely, trading "fix it after it breaks" for "it can't break this way" — the same dry-run-adjacent preference for prevention over repair that applies to other workspace tooling.

## How to apply

1. When a CLI tool suddenly fails with an interpreter-not-found or bad-interpreter error, check whether its underlying Python was recently upgraded or removed before looking at the tool's own changelog.
2. Reinstall or recreate the affected tool's isolated environment against a currently valid interpreter rather than hand-editing its shebang line.
3. After a repair, check for other tools installed the same way around the same time; a single root cause usually breaks more than one at once.
4. Pin the Python version used to install CLI tools (through a version manager) so a system-level upgrade doesn't retroactively invalidate already-installed tools.

## Watch out for

- Treating each broken tool as its own mystery and re-diagnosing a shared root cause from scratch every time.
- Hand-editing a venv's shebang or symlink as a "quick fix" — it resolves the symptom until the next Python upgrade reproduces exactly the same failure.
- Reinstalling a tool without first checking which interpreter is actually current and intended, which can silently recreate the environment against yet another soon-to-be-stale path.

## Related

- [tool-version-pinning-mise-vs-homebrew](tool-version-pinning-mise-vs-homebrew.md)
- [dry-run-first-and-safe-automation](dry-run-first-and-safe-automation.md)

## Sources

- *The Twelve-Factor App*, Adam Wiggins et al. — the "dependencies" and "build, release, run" factors' case for explicit, isolated dependency environments rather than ambient system state, which is exactly what pipx's per-tool venv model implements and why a shared system Python upgrade can still break it. <https://12factor.net/>
- *The Pragmatic Programmer*, Andrew Hunt and David Thomas (Addison-Wesley, 1999/2019) — the general principle of treating a class of recurring failure as a root-cause fix rather than a per-incident patch, applied here to repeated interpreter breakage.

_Created using Anthropic Claude._
