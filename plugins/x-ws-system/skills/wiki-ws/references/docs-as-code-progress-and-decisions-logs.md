# Docs-as-code: progress and decisions logs

Keeping a workspace's "what's done, what's next, and why we chose it" as two append-mostly markdown files, tracked and reviewed exactly like code, beats keeping that knowledge in people's heads or in a wiki no tool ever reads back.

## Key ideas

- A progress log and a decisions log answer two different questions and should stay separate: progress answers "what state is this in and what's left," decisions answer "why does it work this way and what did we rule out."
- Numbering decisions (D1, D2, ...) and referencing that number from commit messages, code comments and other docs turns "why is this here" into a lookup instead of an archaeology project.
- Writing the log at the moment work finishes, not in a later cleanup pass, is the only way either file stays trustworthy; a log reconstructed from memory weeks later quietly loses the constraints and alternatives that mattered most.
- Because these logs live in the repository, they get the same review, versioning and searchability as code — a decision's rationale can be grepped, blamed and linked to the commit that implemented it, which a wiki page detached from the code cannot offer as naturally.
- A decisions log entry should record the alternatives considered and why they were rejected, not just the choice made; the rejected options are exactly what a future reader needs to avoid re-litigating a closed question.

## How to apply

1. Keep "current state and next steps" and "decisions and open questions" as two files, each with a clear, narrow purpose stated at the top.
2. Number decisions sequentially and reference that number anywhere else the decision matters (commit messages, code comments, other docs).
3. Update both logs in the same change that produced the outcome, not as a separate catch-up task — treat it as part of "done," not an afterthought.
4. When revisiting an old decision, add a new, dated entry that supersedes the old one rather than editing history out of the log; the fact that something changed is itself useful information.

## Watch out for

- Letting the progress log become a diary of everything that happened instead of current state; it should be rewritable to reflect "where things stand now," not an append-only narrative that needs scrolling through history to find today's status.
- Recording a decision without its rejected alternatives, which makes the log read as dogma ("we do it this way") instead of reasoning a reader can evaluate and, if circumstances change, revisit.
- Treating these logs as optional documentation that can lag behind the code; once they drift, nobody trusts them enough to read before making a related change, and the whole practice quietly stops paying for itself.

## Related

- [workspace-layout-and-naming-conventions](workspace-layout-and-naming-conventions.md)
- [dry-run-first-and-safe-automation](dry-run-first-and-safe-automation.md)
- [personal-knowledge-sync-and-publishing](personal-knowledge-sync-and-publishing.md)

## Sources

- *Accelerate*, Nicole Forsgren, Jez Humble, and Gene Kim (IT Revolution Press, 2018) — the research finding that documentation quality and discoverability correlates with software delivery performance, cited here for the broader case that docs-as-code is not busywork.
- *The Pragmatic Programmer*, Andrew Hunt and David Thomas (Addison-Wesley, 1999/2019) — the "Documentation" and "DRY" chapters' argument that documentation close to the artifact it describes, and kept current as part of doing the work, survives where detached documentation rots.

_Created using Anthropic Claude._
