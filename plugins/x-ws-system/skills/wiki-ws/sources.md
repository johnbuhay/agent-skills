# Sources

Built 2026-12-31 as the companion wiki for the rewritten `workspace-maintainer` agent
and its skill bundle (D67). See each page's own "Sources" section for which backs
which idea; several books recur across pages with a different angle each time.

- Kief Morris, *Infrastructure as Code* (2nd ed., O'Reilly) — reproducibility, declared
  source of truth, and structure-as-designed-artifact, applied across repo caching,
  worktrees, tool versioning and workspace layout.
- *The Pragmatic Programmer*, Andrew Hunt and David Thomas (Addison-Wesley,
  1999/2019, 20th anniversary ed.) — DRY, documentation close to the work, root-cause
  fixes over per-incident patches, and treating project structure as designed.
- *Site Reliability Engineering*, Google / Betsy Beyer, Chris Jones, Jennifer Petoff,
  Niall Richard Murphy (O'Reilly, 2016) — safe, idempotent, re-runnable automation and
  the toil/change-management chapters.
- *The Site Reliability Workbook*, Google (O'Reilly, 2018) — building confidence in
  automation before granting it unattended authority.
- *Accelerate*, Nicole Forsgren, Jez Humble, and Gene Kim (IT Revolution Press, 2018) —
  documentation quality and discoverability correlated with delivery performance.
- *Docs Like Code*, Anne Gentle (XML Press) — documentation as a built, synced artifact.
- *Pro Git*, Scott Chacon and Ben Straub (free-to-read, Apache 2.0 licensed) —
  the worktree and branch model.
- *The Twelve-Factor App*, Adam Wiggins et al. (open methodology) — config out of
  code, explicit pinned dependencies, applied to tool versions and plugin pinning —
  <https://12factor.net/>
- Anthropic's published Claude Code documentation on plugins and marketplaces
  (product documentation, restated here in original wording) — <https://docs.claude.com/>

As with `wiki-craft` and `wiki-x`: the books above are commercially copyrighted with
no open license. Every page restates a named concept in original wording; none
reproduces verbatim text. Concepts are not copyrightable, only specific expression
is — citations are ordinary scholarly attribution, not a license grant.
