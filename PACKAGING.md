# Packaging skills and agents

The root directories contain the instructions users install. Committed
packages in `plugins/` let Claude Code install directly from GitHub without a
local build. The marketplace registration comes from the same manifests.

## Edit a component

1. Run `npm ci --ignore-scripts` once after cloning or changing the lockfile.
2. Change the root skill or agent. Keep scripts and assets beside their
   skill. Use `${CLAUDE_SKILL_DIR}` in Claude Code commands and explain how to
   locate the script relative to SKILL.md for other clients.
3. Edit the relevant composition manifest. Bump each affected plugin version
   before release. Preserve public invocation names.
4. Run `make build-plugins` and inspect the diff. Include both the canonical
   files and generated packages in a single change.
5. Run `make check-all`. Preview the catalogs in `site-preview/`.

## Manifest contract

Start with [go-development.yaml](manifests/go-development.yaml). Each file
except `marketplace.yaml` describes one plugin. Its filename matches `name`.
Set `version`, `category`, `description`, `keywords`, `skills` and `agents`.
Use an empty list when a component type is absent.

| Field | Meaning |
|---|---|
| `skills[].source` | Directory in `skills/`. List every support file in `manifests/resources.json` relative to this directory. |
| `skills[].name` | Optional installed name. The builder adapts the directory and YAML name. |
| `skills[].argument_hint` | Claude-only command hint added to plugin frontmatter. |
| `skills[].plugin_scripts` | Move this skill’s scripts to plugin-level `scripts/` during packaging and adapt the runtime path. |
| `agents[].source` | Directory and Markdown basename under `agents/`. |
| `optional_skills` | Additional skills to consult when available. The installer leaves these alone. |
| `external_names` | Optional standalone name to external plugin identifier mappings. |

Mark inline references with `` `argo-cd`<!-- skill --> ``,
`` `helm-cartography`<!-- optional-skill --> `` or
`` `argo-operator`<!-- agent --> ``. The builder qualifies marked names
and removes the marker. Ordinary identifiers and fenced examples stay literal.

Each agent owns `agents/<name>/dependencies.yaml`. Its `required` and
`optional` lists must match the marked skill references. Use `[]` for an
empty list. Each plugin providing the agent must bundle every required skill.
The installer checks for duplicate agent names across nested Markdown files
before writing dependencies. It reuses identical files at the intended path.

Keep plugin-only hooks,
icons, README files and integration tests under their plugin directory.
The Argo hook is absent from standalone installs.

## Validation and recovery

- `make check-plugin-versions` compares package files against the merge base
  with `origin/main`. Set `PLUGIN_BASE` to an available commit for other bases.
- `make check-agents`, `make check-manifests`, `make check-packaging` and
  `make check-catalogs` run their respective test groups.
- `make check-standalone` validates skill metadata and tests agent dependency
  resolution, complete resource copies, permissions and install conflicts.
- `make check-plugin-drift` compares expected bytes, file paths and executable
  bits in memory. It never updates the checkout. Unexpected generated files
  require inspection before removal. Symlinks are rejected.
- `make check-plugins` includes drift detection, package installation,
  namespace discovery, Argo, Go and Helm fixtures. See
  [model checks](scripts/plugin-scenarios.md) for optional live tests.
- `make check-all` includes the upstream skill validator, which downloads a
  pinned script. The PR workflow runs without a model key.
- `make build-catalog` previews four JSON catalogs from the working tree.
  `make build` writes the release index and artifacts to `dist/` and four
  catalogs to `site/` from the committed tree. The published skill index
  contains skills only. The supplementary files describe agents, plugins,
  optional dependencies and invocation aliases.

Never install into a real user profile for tests. Use a fresh `DEST` and
compare the resulting files. If an existing installation differs, review its
local edits before replacing it. The installer does not delete stale files.
