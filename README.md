# agent-skills

A collection of skills for AI agents. Skills are packaged instructions and scripts that extend agent capabilities.

Skills follow the [Agent Skills](https://agentskills.io/) format.
Project follows the [Vercel Labs / Agent Skills](https://github.com/vercel-labs/agent-skills) standard.

## Available Skills

### Crisp and Lucid

Enforce a brief, clear, intelligent, and approachable communication style.

**Use when:**

- Drafting and rewriting
- Summarizing messages, documentation, PR descriptions, emails
- Explanations where the tone should be concise and easy to understand without sounding cold or abrupt

### API and RFC Design

Design consistent REST/RPC APIs and write concise technical RFCs comparing architecture options and trade-offs.

**Use when:**

- Designing new endpoints, schemas, system interfaces, or architecture proposals

## Installation

```bash
npx skills add <org-or-user>/agent-skills
```

## Usage

Skills are automatically available once installed. The agent will use them when relevant tasks are detected.

**Examples:**

```
lorem ipsum ...
```

## Discovery index

A push to `main` that changes `skills/` or `agents/` runs the **Agent Skills
Discovery** workflow (it can also be run by hand). It publishes an immutable
GitHub release with an Agent Skills discovery index and one artifact per skill.
It then deploys `catalog.json` (the same entries plus a `markdownUrl` for each `SKILL.md`, pinned to the release
commit, and each skill's
optional `metadata.short_description` as `shortDescription` and
`metadata.category` as `category`) to
<https://johnbuhay.github.io/agent-skills/catalog.json>, which the
[skills directory](https://johnbuhay.github.io/skills/) reads, so a release
needs no rebuild of that site. Agents are not yet part of the index or catalog. Build the same artifacts locally (release files
in `dist/`, the catalog in `site/`) with:

```bash
npm ci --ignore-scripts
node scripts/build-discovery-index.mjs https://example.com/skills
```

## Check the skills

Every workflow task has a `make` target, so it also runs without GitHub:

```bash
make check     # specification check and Anthropic's quick_validate.py
make build     # discovery index and catalog into dist/ and site/
make publish   # dry run; PUBLISH=1 releases dist/
```

`scripts/check-skills.py` checks each `SKILL.md` against the
[Agent Skills specification](https://agentskills.io/specification). The **Check Skills** workflow runs
the same targets; for now it is started by hand from the Actions tab.

## Skill Structure

Each skill contains:

- `SKILL.md` - Instructions for the agent
- `scripts/` - Helper scripts for automation (optional)
- `references/` - Supporting documentation (optional)

## License

[MIT](./LICENSE)

## Author a plugin marketplace

Build with Go 1.25 or newer. Run these commands from the repository root to
create a separate marketplace in a temporary directory.

```sh
make marketplace
cli="$PWD/bin/agent-plugin-marketplace"
cd "$(mktemp -d)"
"$cli" init team-tools --owner "Platform Engineering"
cd team-tools
"$cli" plugin-init example --description "Example plugin" --with skills,agents
"$cli" plugin-validate plugins/example
"$cli" plugin-add ./plugins/example
"$cli" validate --strict
```

By default the catalog lives in `.agent-plugin/marketplace.json` and each
plugin has a `.agent-plugin/plugin.json`. Add **`--claude` to every command**
to select `.claude-plugin` instead. Use a marketplace name such as
`team-tools` because Claude reserves `agent-skills`. The CLI works offline
and leaves installed plugins and user settings alone.

| Command | Behavior |
|---|---|
| `init [directory] --owner NAME` | Create the catalog and `plugins/`. The directory defaults to the current directory. Override its basename with `--name`. Optional flags include `--email`, `--description` and `--version`. |
| `plugin-init NAME` | Create `plugins/NAME` without registration. Accepts `--description`, `--version` and `--with skills agents commands hooks mcp lsp output-styles` (choose any subset). |
| `plugin-add LOCATION` | Register a local path relative to the marketplace root or specify a remote source below. |
| `plugin-remove NAME` | Remove the entry and keep the files. **`--delete` recursively deletes the matching unshared `plugins/NAME` directory**, including uncommitted files. Preview with `--dry-run`. |
| `plugin-validate [directory]` | Check the plugin manifest, component paths, JSON configuration files, and skill YAML names and descriptions. |
| `validate [directory]` | Check layout, owner, names, duplicate entries, local and remote sources, plugin metadata and plugins under `plugins/`. |

Run plugin creation and registration commands from the marketplace root.
Use lowercase kebab-case names. Neither initializer overwrites an existing
manifest. Catalog updates preserve unknown fields and replace the file
atomically. Run one writer at a time.

Both validators default to the current directory. Missing descriptions,
unregistered plugin folders, metadata differences and existing command
sources produce warnings. Use `--strict` to fail on warnings. Local plugins
require explicit paths and plugin manifests. The CLI does not support
`metadata.pluginRoot`.
Validation covers the local conventions above and does not execute plugins.

Use `--dry-run` to check an operation without writing, `--json` for command
results on stdout, and `--help` for usage. Exit codes are 0 for success,
1 for validation or operation failures and 2 for usage errors.

Run `make marketplace-test` for tests and vet. With Claude Code installed,
run `TEST_CLAUDE=1 go test ./internal/cli -run TestClaudeCompatibility -count=1`
to check a generated marketplace and plugin with Claude's validator.


### Remote plugin sources in v0.2.0

Run these examples from a marketplace root. Add `--claude` to each command
for a Claude catalog. Replace the example locations with your own.

```sh
"$cli" plugin-add org/tool --source github --name tool --ref main
"$cli" plugin-add https://git.example.org/team/ops.git --source url --name ops
"$cli" plugin-add org/mono --source git-subdir --path plugins/docs --name docs
"$cli" plugin-add @org/checks --source npm --name checks --version 1.2.3
"$cli" plugin-add https://example.org/lint.zip --source archive --name lint
"$cli" validate --strict
```

Remote entries require `--name` and accept `--description`. The CLI writes
[Claude source objects](https://code.claude.com/docs/en/plugins/marketplace-reference)
to the catalog. Registration and validation check metadata offline. They do
not fetch files, verify remote availability or check downloaded contents.

- Git sources accept `--ref` and `--sha` (40 lowercase hex characters).
  Use HTTPS or `git@host:org/repo.git` for Git URLs. For `git-subdir`,
  provide a Git URL or GitHub shorthand and a repository-relative `--path`.
- npm accepts a package name or HTTPS tarball and an optional HTTPS
  `--registry`. Use `--version` for a package pin.
- HTTPS ZIP archives accept `--sha256` (64 hex characters).
- Supply URLs without embedded credentials, queries or fragments.
  Remove a remote entry with `plugin-remove NAME`. The CLI rejects
  `--delete` for remote entries.
