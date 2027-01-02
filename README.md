# agent-skills

Install individual [skills](skills/) and [agents](agents/) or use a complete
Claude Code plugin. The same definitions drive both distributions. Choose
one installation per capability to avoid overlapping activation.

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

## Standalone skills and agents

Install an individual skill from GitHub.

```bash
npx skills add johnbuhay/agent-skills --skill go-development
```

From a clone, install a Claude Code agent with its required skills, or install
a single skill with all its resources. These examples use a project-local
Claude directory. Omit DEST to install into `~/.claude`.

```bash
npm ci --ignore-scripts
make install-agent AGENT=go-developer DEST="$PWD/.claude"
make install-skill SKILL=argo-lint DEST="$PWD/.claude"
```

The installer reuses identical files and stops on conflicts. The Argo
confirmation hook is available only with the marketplace plugin.

| Standalone agent | Marketplace agent |
|---|---|
| `argo-developer` | `argoproj:argo-developer` |
| `argo-operator` | `argoproj:argo-operator` |
| `go-developer` | `go-development:go-developer` |
| `silent-cartographer` | `silent-cartographer:silent-cartographer` |

| Standalone skill | Marketplace invocation |
|---|---|
| `/helm-cartography` | `/silent-cartographer:x-helm-style` |
| `/go-development` | `/go-development:go-development` |
| `/argo-diagnose` | `/argoproj:diagnose` |
| `/argo-lint` | `/argoproj:lint` |
| `/argo-upgrade-check` | `/argoproj:upgrade-check` |
| `/argo-cd` and other project skills | `/argoproj:argo-cd` and corresponding names |

## Development

Edit [root skills](skills/), [root agents](agents/) and [composition manifests](manifests/).
List support files in [resources.json](manifests/resources.json) and keep each
agent’s `dependencies.yaml` beside its Markdown file.
See [Packaging](PACKAGING.md) for ownership, validation and release details.

```bash
npm ci --ignore-scripts
make build-plugins
make check-all
```

## Discovery

`make build-catalog` previews working-tree catalogs in `site-preview/`.
The discovery workflow publishes skill artifacts and an index on GitHub
Releases and deploys four catalogs to GitHub Pages from the same commit.

| Catalog | Contents |
|---|---|
| [catalog.json](https://johnbuhay.github.io/agent-skills/catalog.json) | Skills and pinned artifact links for the [skills directory](https://johnbuhay.github.io/skills/) |
| `agents.json` | Agent Markdown links, tools and required skills |
| `plugins.json` | Versions, categories and install commands |
| `relationships.json` | Plugin membership, aliases and dependencies |

## License

[MIT](./LICENSE)
