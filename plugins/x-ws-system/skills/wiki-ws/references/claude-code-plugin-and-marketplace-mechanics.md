# Claude Code plugin and marketplace mechanics

A Claude Code plugin bundles skills, agents and commands into one installable unit distributed through a marketplace manifest, which means keeping plugins current is a dependency-management problem, not a one-time install.

## Key ideas

- A marketplace is just a manifest (a list of plugin names, versions and sources) that a registry serves; installing a plugin pins the version available at install time, and nothing re-checks that pin automatically.
- Because plugins can carry skills, subagents and slash commands together, a stale plugin silently means stale guidance everywhere it's used — the drift is invisible until someone notices a skill behaving differently from its documented behavior.
- Treating plugin updates like dependency updates in any other project — check what's installed, compare to what the marketplace currently offers, update deliberately — turns an invisible drift problem into a routine, reviewable check.
- A plugin's install state (what's installed, from which marketplace, at which version) is itself workspace state worth tracking in a config file, the same way a lockfile tracks application dependencies, so "what do I have installed" is a read, not an investigation.
- Scoping which marketplaces and plugins a given profile or workspace trusts matters the same way scoping which package registries a build trusts matters: an unreviewed marketplace is a supply-chain surface exactly like an unreviewed package registry.

## How to apply

1. Keep a record of which marketplaces are added and which plugins are installed from each, separate from the plugins' own content.
2. Periodically (or via a script) compare installed plugin versions against what each marketplace currently serves, and report the diff rather than silently auto-updating.
3. Before adding a new marketplace, check who publishes it and what it's allowed to put into the environment (skills run with real tool access), the same scrutiny given to a new package registry or base image source.
4. When a plugin bundles an agent or skill the workspace already has a conflicting or overlapping one for, resolve the overlap deliberately (rename, scope, or remove one) rather than leaving two similar-sounding tools for a future session to pick between at random.

## Watch out for

- Assuming "installed" means "current" — a plugin pins to the version present at install time until something explicitly checks and updates it.
- Adding a marketplace because one plugin in it looked useful, which also grants trust to every other plugin that marketplace could later add or update without a fresh look.
- A plugin's skill or agent silently shadowing or duplicating a workspace's own hand-built tooling with similar scope, which splits "where do I look for this" into two places with no clear rule for which wins.

## Related

- [profile-driven-config-for-reusable-tooling](profile-driven-config-for-reusable-tooling.md)
- [personal-knowledge-sync-and-publishing](personal-knowledge-sync-and-publishing.md)
- [dry-run-first-and-safe-automation](dry-run-first-and-safe-automation.md)

## Sources

- *The Twelve-Factor App*, Adam Wiggins et al. — the "dependencies" factor's argument for explicitly declared, pinned dependencies versus ambient environment state, applied here to plugin versions rather than language packages. <https://12factor.net/>
- Anthropic's published Claude Code documentation on plugins and marketplaces (product documentation, not a licensed text; cited for the mechanics of manifests and installation this page describes, restated here in original wording) — <https://docs.claude.com/>

_Created using Anthropic Claude._
