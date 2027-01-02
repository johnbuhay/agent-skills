# Working in agent-skills

This repository distributes Claude Code plugins and standalone agent skills.
Read the relevant entry point before changing behavior.

## Marketplace

- `.claude-plugin/marketplace.json` registers each plugin by name and relative source.
  Match its name and description to `plugins/<name>/.claude-plugin/plugin.json`.
- Keep each plugin self-contained. Put agents in `agents/`, skills in
  `skills/<kebab-case-name>/SKILL.md`, optional references beside their skill,
  and lifecycle hooks in `hooks/hooks.json`. Resolve runtime files from
  `${CLAUDE_PLUGIN_ROOT}`. Use namespaced skills and make optional dependencies explicit.
- Argo configuration and operations belong to argoproj. Use silent-cartographer
  for generic Helm chart work and go-development for Go code. Keep reviews and diagnosis read-only.
- Top-level `skills/` and `agents/` ship separately. Preserve their invocation
  names and check both distributions before sharing or removing definitions.

## Standalone skills

Use a matching directory and YAML name, a description with recognizable
requests and exclusions, and a concise SKILL.md. Link supporting references
directly. Keep scripts relative to the package and clean up temporary files.
Preserve upstream attribution and licenses.

## Verification and releases

Run `make check-plugins` for marketplace changes with Claude Code, Python 3.10+,
uv, Helm, Bash, Node.js 22+ and Go 1.22+ with race support on PATH. Use temporary fixtures with no production credentials.
For a workspace integration check, set WORKSPACE_PLUGINS to the absolute
directory containing the local plugins. Follow scripts/plugin-scenarios.md for
model checks. Report skipped checks separately.

Run `make check` for standalone skill changes. The discovery index builds from
HEAD. Before releasing a changed plugin, update its manifest version, check the
catalog entry and validate the packaged files again. Publish only when requested.
