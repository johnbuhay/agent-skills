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

Every change to a skill on `main` publishes an immutable GitHub release with
an Agent Skills discovery index and one artifact per skill. Build the same
artifacts locally with:

```bash
npm ci --ignore-scripts
node scripts/build-discovery-index.mjs https://example.com/skills
```

## Skill Structure

Each skill contains:

- `SKILL.md` - Instructions for the agent
- `scripts/` - Helper scripts for automation (optional)
- `references/` - Supporting documentation (optional)

## License

[MIT](./LICENSE)
