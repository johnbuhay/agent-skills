# Personal knowledge sync and publishing

Mirroring local notes into a hosted wiki turns write-once scratch files into something a team or a future self can find, but only if the sync is one-way, idempotent, and honest about what it will overwrite.

## Key ideas

- Treat the local markdown tree as the source of truth and the hosted wiki as a generated mirror; editing the hosted copy directly creates a fork that the next sync will silently clobber.
- A page tree that mirrors the local directory structure (rather than a flat dump) keeps the mapping between "where I wrote this" and "where it lives" obvious to both the tool and the reader.
- Detecting conflicts (the hosted page changed since the last sync) and refusing to overwrite blindly is what makes a sync tool trustworthy enough to run unattended.
- A dry run that lists exactly which pages would be created, updated or left alone turns "did this publish what I meant?" from a guess into something checked before it happens.
- Removing a page from the hosted side should be a deliberate, named action, not an automatic consequence of deleting the local file — publishing and un-publishing carry different risk.

## How to apply

1. Pick one local directory tree as the sync root and mirror its structure as the hosted page hierarchy, rather than flattening or reorganizing on the way up.
2. Record enough state after each sync (a page ID, a content hash or timestamp) to detect "hosted copy changed out from under us" before the next run.
3. Default every sync to a dry run that prints a one-line plan per page (create / update / skip / conflict); require an explicit flag to apply it.
4. Make removing a hosted page its own command, confirmed separately from a routine sync, and keep it scoped to pages the tool itself created.
5. Keep the sync's target (which space, which parent page) in a small config file, not hardcoded, so the same tool serves more than one person's setup.

## Watch out for

- A sync that always wins ties in its own favor: if the hosted page was hand-edited after the last sync, silently overwriting it loses that edit with no trace.
- Publishing material that was fine as a private note but was never meant for the audience the hosted space actually has — treat the first sync of any new area as a decision, not a default.
- Letting the local-to-hosted mapping drift (renamed files, moved directories) without a rebuild step, so the tool's idea of "what maps to what" quietly goes stale.

## Related

- [docs-as-code-progress-and-decisions-logs](docs-as-code-progress-and-decisions-logs.md)
- [dry-run-first-and-safe-automation](dry-run-first-and-safe-automation.md)
- [profile-driven-config-for-reusable-tooling](profile-driven-config-for-reusable-tooling.md)

## Sources

- *Docs Like Code*, Anne Gentle (XML Press) — on treating documentation as an artifact built and synced through tooling rather than maintained by hand in two places at once.
- The Pragmatic Programmer, David Thomas and Andrew Hunt (Addison-Wesley, 20th anniversary ed.) — on automation and the "don't repeat yourself" discipline applied to where knowledge lives.

_Created using Anthropic Claude._
