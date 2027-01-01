# wiki-ws index

## Repo and branch management

- [repo-cache-and-mirroring-strategy](references/repo-cache-and-mirroring-strategy.md): A local repo cache is a disposable mirror of origin, not a workspace: a tool keeps it on the default branch so every checkout, clone or worktree can be stamped from a known-good copy instead of hitting the network each time.
- [git-worktree-workflow-design](references/git-worktree-workflow-design.md): A git worktree lets one repository check out several branches at once, each in its own directory, sharing a single object store — the right tool for working on more than one branch of the same repo without clone duplication or stash juggling.

## Tooling and environment

- [tool-version-pinning-mise-vs-homebrew](references/tool-version-pinning-mise-vs-homebrew.md): Two different jobs get confused under "installing tools": pinning an exact, project-relevant version of a CLI or language runtime (mise's job) versus keeping a general-purpose package and its system dependencies up to date on a single machine (Homebrew's job).
- [cli-tool-repair-and-python-venv-hygiene](references/cli-tool-repair-and-python-venv-hygiene.md): A pipx-installed CLI tool points its shebang at a specific Python interpreter path at install time; when a package manager upgrades or removes that interpreter later, every tool installed against it breaks the same way, all at once, for a reason that has nothing to do with the tool itself.
- [claude-code-plugin-and-marketplace-mechanics](references/claude-code-plugin-and-marketplace-mechanics.md): A Claude Code plugin bundles skills, agents and commands into one installable unit distributed through a marketplace manifest, which means keeping plugins current is a dependency-management problem, not a one-time install.

## Safe automation and documentation

- [dry-run-first-and-safe-automation](references/dry-run-first-and-safe-automation.md): A script that moves, deletes or overwrites anything should default to only showing what it would do, and require a separate, explicit flag to actually do it — the automation equivalent of reading a Terraform plan before applying it.
- [docs-as-code-progress-and-decisions-logs](references/docs-as-code-progress-and-decisions-logs.md): Keeping a workspace's "what's done, what's next, and why we chose it" as two append-mostly markdown files, tracked and reviewed exactly like code, beats keeping that knowledge in people's heads or in a wiki no tool ever reads back.
- [personal-knowledge-sync-and-publishing](references/personal-knowledge-sync-and-publishing.md): Mirroring local notes into a hosted wiki turns write-once scratch files into something a team or a future self can find, but only if the sync is one-way, idempotent, and honest about what it will overwrite.

## Workspace structure and reusable tooling

- [workspace-layout-and-naming-conventions](references/workspace-layout-and-naming-conventions.md): A workspace's directory layout is a contract: once a path's meaning is documented, every script, skill and habit can rely on it without re-deriving intent each time.
- [profile-driven-config-for-reusable-tooling](references/profile-driven-config-for-reusable-tooling.md): Writing a script to take a named profile argument that points at an external config file — rather than hardcoding one team's or one organization's specifics into the script itself — is what lets the same tool serve more than one context without forking it.

_Created using Anthropic Claude._
