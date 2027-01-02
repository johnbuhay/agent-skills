# agent-skills

A collection of skills for AI agents. Skills are packaged instructions and scripts that extend agent capabilities.

Skills follow the [Agent Skills](https://agentskills.io/) format.
Project follows the [Vercel Labs / Agent Skills](https://github.com/vercel-labs/agent-skills) standard.

## Claude Code marketplace

Run these commands in Claude Code to install the plugins you need.

```text
/plugin marketplace add johnbuhay/agent-skills
/plugin install argoproj@johnbuhay-marketplace
/plugin install go-development@johnbuhay-marketplace
/plugin install silent-cartographer@johnbuhay-marketplace
```

- [argoproj](plugins/argoproj/README.md) covers Argo development, operations and chart configuration.
- [go-development](plugins/go-development/README.md) covers Go engineering, testing and profiling.
- [silent-cartographer](plugins/silent-cartographer/README.md) covers Helm chart design, review and testing.

Run `make check-plugins` locally and see the [behavior scenarios](scripts/plugin-scenarios.md).

## Standalone skills

Install a skill separately with `npx skills add johnbuhay/agent-skills --skill crisp-and-lucid`.
See [skills](skills/) for available packages. The standalone Helm skill is
`helm-cartography`. The marketplace plugin exposes `silent-cartographer:x-helm-style`.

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
