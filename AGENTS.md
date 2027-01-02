# Working in agent-skills

## Authoring

- Edit portable skills in `skills/<name>/SKILL.md`. Use matching kebab-case
  names and short descriptions with concrete triggers. Keep references,
  assets and executable scripts together. Preserve attribution and licenses.
- Edit each Claude Code agent in `agents/<name>/<name>.md`. Give it an
  assignment, explicit tools, permission boundaries and a handoff. Load
  required skills by their standalone names. Keep reviews read-only.
- Keep Go implementation in go-development, chart work in helm-cartography
  and Argo configuration and operations in the Argo skills.
- List skill resources in `manifests/resources.json` and agent dependencies
  in `agents/<name>/dependencies.yaml`. Configure composition, aliases and versions in
  `manifests/*.yaml`. The marketplace owner and schema URLs live in
  `manifests/marketplace.yaml`. See [the packaging guide](PACKAGING.md).
- Edit plugin-specific README files, icons, hooks and integration tests
  directly in `plugins/`. The builder owns plugin skills, agents, promoted
  scripts, plugin.json files and .claude-plugin/marketplace.json. Fix drift
  at its source. Never edit a generated copy to change behavior.

## Verification

Install the locked Node dependencies with `npm ci --ignore-scripts`. Run
`make build-plugins` after canonical edits and include generated outputs in
the same change. Inspect the diff for unexpected namespace or permission
changes. Update changed package versions before release.

Run `make check-all` with Node.js 22+, Claude Code, Python 3.11+, uv, Helm,
Bash and Go 1.22+ with race support. Use temporary fixtures and no production
credentials. Set WORKSPACE_PLUGINS to an absolute directory for the optional
integration run. Follow [behavior checks](scripts/plugin-scenarios.md) for
authenticated probes and report skipped checks separately.

Preview working files with `make build-catalog`. Release artifacts are built
from HEAD. Publish only when requested.
