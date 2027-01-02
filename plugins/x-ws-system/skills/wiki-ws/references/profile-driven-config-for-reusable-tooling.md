# Profile-driven config for reusable tooling

Writing a script to take a named profile argument that points at an external config file — rather than hardcoding one team's or one organization's specifics into the script itself — is what lets the same tool serve more than one context without forking it.

## Key ideas

- The split is between mechanism and policy: the script knows *how* to do a job (sync a cache, generate ticket directories, sample metrics); the profile config says *what* for this particular context (which sources, which project keys, which labels) — mixing the two means every new context requires editing code instead of adding data.
- A profile file is just configuration, so it gets the same treatment any config does: a tracked example file with the shape documented, and the real, specific file kept out of version control or clearly marked as context-specific.
- Keeping company- or team-specific values out of a general tool's source entirely (not just out of its defaults) is what allows the tool to be shared or published without carrying anyone's internal details along with it.
- A script that resolves "which profile" from an explicit argument, rather than from ambient environment state (current directory, a guessed default), is far easier to reason about when more than one profile exists side by side.
- Profiles compose well with dry-run-first design: the profile decides the targets, the dry-run shows what the script would do to them, and nothing about the profile mechanism needs to be trusted blindly for that preview to be accurate.

## How to apply

1. When a script's behavior needs to differ per team, org or project, add a profile argument and an external config file before adding more code branches or flags.
2. Ship a `.example` version of any profile config with the real shape documented, and keep the filled-in, specific version out of version control (or clearly separated and git-ignored).
3. Keep every profile-specific value (names, keys, URLs, labels) out of the script's source entirely; if the script needs a default, make it an explicit, documented default in the example config, not a hardcoded fallback in code.
4. Document, once, how to add a new profile, so scaling to a second or third context is "copy the example and fill it in," not "read the script to figure out what it expects."

## Watch out for

- Letting "just one more org-specific flag" accumulate in the script itself until the tool is no longer general-purpose, just a thin wrapper around one organization's assumptions.
- A profile config that silently falls back to a hardcoded default buried in the script when a key is missing, which hides a misconfiguration instead of failing loudly.
- Committing a filled-in profile file by mistake alongside its `.example` counterpart, which is exactly how organization-specific identifiers end up in a public or shared repository.

## Related

- [tool-version-pinning-mise-vs-homebrew](tool-version-pinning-mise-vs-homebrew.md)
- [claude-code-plugin-and-marketplace-mechanics](claude-code-plugin-and-marketplace-mechanics.md)
- [dry-run-first-and-safe-automation](dry-run-first-and-safe-automation.md)

## Sources

- *The Twelve-Factor App*, Adam Wiggins et al. — the "config" factor: strict separation of config from code, and storing config in the environment rather than in source. <https://12factor.net/>
- *The Pragmatic Programmer*, Andrew Hunt and David Thomas (Addison-Wesley, 1999/2019) — the chapter on configuration and metadata-driven software, arguing for pushing environment- and deployment-specific detail out of code and into data a program reads.

_Created using Anthropic Claude._
