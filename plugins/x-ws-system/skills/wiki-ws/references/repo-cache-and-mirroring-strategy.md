# Repo cache and mirroring strategy

A local repo cache is a disposable mirror of origin, not a workspace: a tool keeps it on the default branch so every checkout, clone or worktree can be stamped from a known-good copy instead of hitting the network each time.

## Key ideas

- The cache's only job is mirroring a remote's default branch; anything that needs to diverge (a feature branch, an experiment) belongs in a separate working copy stamped from the cache, never committed into the cache itself.
- A config file that lists which sources (users, orgs, teams) to mirror should be the single place that decides what enters the cache, with a separate sync step that acts on that list — splitting "what do we mirror" from "go mirror it" keeps the list reviewable and the sync idempotent.
- Treating the cache as read-only and the sync as safe to re-run (fetch-and-fast-forward, never force) means a corrupted or stale local copy is fixed by re-running the sync, not by manual git surgery.
- Pruning entries that fall out of the source list needs its own deliberate, auditable step (an orphans archive, a dry-run list) rather than silent deletion, since "no longer in the config" and "safe to delete" are not the same claim.
- Because the cache is disposable, nothing that must survive a `rm -rf` and re-sync — notes, in-progress edits, generated artifacts — should ever live inside it.

## How to apply

1. Keep the list of mirrored sources in one hand-editable config file, separate from the generated list of repos it expands to.
2. Make the sync step fetch-and-fast-forward only, safe to re-run, and have it refuse to touch anything with local modifications rather than guess what the user meant.
3. When a source stops being mirrored, move its directory into a dated, append-only archive location instead of deleting it outright, so a mistaken removal is still recoverable.
4. Never clone directly into the cache by hand and never leave ad hoc numbered duplicates (`repo-2`, `repo-3`) beside it; if a one-off copy is needed, make it in a clearly separate directory, stamped from the cache.

## Watch out for

- Treating the cache as a place to make changes "just this once" — the next sync will fast-forward over local commits that were never pushed anywhere else, or refuse to run and leave the mess for later.
- A sync tool that force-pushes or force-resets to match origin: that is exactly how an uncommitted local change gets silently destroyed instead of merely blocked.
- Pruning logic that deletes immediately instead of archiving — a source removed from config by a typo should be a one-line fix, not a re-clone from scratch.

## Related

- [git-worktree-workflow-design](git-worktree-workflow-design.md)
- [workspace-layout-and-naming-conventions](workspace-layout-and-naming-conventions.md)
- [dry-run-first-and-safe-automation](dry-run-first-and-safe-automation.md)

## Sources

- Kief Morris, *Infrastructure as Code* (2nd ed., O'Reilly) — the idea of treating infrastructure definitions (and by extension, mirrored source) as reproducible from a declared source of truth rather than hand-maintained state.
- *Site Reliability Engineering*, Google / Betsy Beyer et al. (O'Reilly, 2016) — automation that is safe to re-run and idempotent as a core property of good operational tooling, discussed throughout the automation and toil chapters.

_Created using Anthropic Claude._
