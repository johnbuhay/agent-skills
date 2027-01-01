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

A push to `main` that changes `skills/`, `agents/` or `plugins/` runs the **Agent Skills
Discovery** workflow (it can also be run by hand). It publishes an immutable
GitHub release with an Agent Skills discovery index and one artifact per skill.
It then deploys `catalog.json` (the same entries plus a `markdownUrl` for each `SKILL.md`, pinned to the release
commit, and each skill's
optional `metadata.short_description` as `shortDescription` and
`metadata.category` as `category`) to
<https://johnbuhay.github.io/agent-skills/catalog.json>, which the
[skills directory](https://johnbuhay.github.io/skills/) reads, so a release
needs no rebuild of that site. The index covers skills in `skills/` and `plugins/*/skills/`, except private `wiki-*`
skills. Agents are not yet part of the index or catalog. Build the same artifacts locally (release files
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
