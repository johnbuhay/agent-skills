# Claude Code and Codex

Resolve the installed client, version, launch directory, and deployment mode before relying on optional keys or loader behavior. Use the runtime's official documentation for schema and lifecycle semantics.

| Component | Claude Code | Codex |
|---|---|---|
| Repository instructions | `CLAUDE.md` and scoped rules under `.claude/rules/` | `AGENTS.md`, with `AGENTS.override.md` taking precedence at its directory level |
| Repository skill | `.claude/skills/<name>/SKILL.md` | `.agents/skills/<name>/SKILL.md` |
| Repository custom agent | Markdown with YAML frontmatter under `.claude/agents/` | TOML under `.codex/agents/` |
| Plugin manifest | `.claude-plugin/plugin.json` | `.codex-plugin/plugin.json` |

## Shared skills

Keep the portable entry point in `SKILL.md` with YAML `name` and `description`. Match the name to the directory. Put reference material next to the entry point and use relative links. Verify each runtime's optional frontmatter and invocation controls before relying on them. An explicit local invocation is typically `/skill-name` in Claude Code or `$skill-name` in Codex.

Codex supports symlinked skill directories in its discovery paths. A relative link from `.agents/skills/` to a canonical `.claude/skills/` directory can serve both clients in a Git checkout. Verify the link in supported checkout environments, and verify packaged copies independently because installers may handle links differently.

## Claude Code

For instructions, use `CLAUDE.md` for shared repository constraints and verify imports and path-scoped rule activation in the directories that matter. Instructions guide behavior. Use supported permission controls and hooks for enforcement.

For agents, start with `name`, `description`, and the Markdown assignment. Verify optional tools, skills, model, and permission keys in the subagent reference, including any restrictions on plugin-provided agents.

For plugins, retain standard component locations when they fit and use documented manifest paths for exceptions. Resolve bundled resources with `${CLAUDE_PLUGIN_ROOT}` in contexts where Claude Code expands it. Test an isolated local load with `claude --plugin-dir <path>`, then verify the installed scope and namespaced invocation. Read the exact event's input, output, and exit behavior before writing a hook. Blocking, feedback, and continuation vary by event.

- [Best practices](https://code.claude.com/docs/en/best-practices), [skills](https://code.claude.com/docs/en/skills), [project instructions](https://code.claude.com/docs/en/memory), and [subagents](https://code.claude.com/docs/en/sub-agents)
- [Plugin creation](https://code.claude.com/docs/en/plugins/create), [manifest](https://code.claude.com/docs/en/plugins/manifest-reference), [hooks reference](https://code.claude.com/docs/en/hooks), and [Anthropic plugin development examples](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/plugin-dev)

## Codex

For instructions, verify the chain from the repository root to the launch directory, including override files and documented size limits. Use the conventional plural `AGENTS.md`. The filename `AGENT.md` requires a configured fallback to be discovered through that mechanism.

For agents, start with TOML `name`, `description`, and `developer_instructions`. Verify the effective sandbox, available tools and skills, and whether delegation is enabled and authorized. A Claude Markdown agent needs a Codex adapter when migrating.

For plugins, use the OpenAI manifest schema and include only supported components. Validate relative paths, distribution configuration, and discovery after installation on the intended surface. Verify hook configuration and capabilities for the installed Codex version before porting a Claude hook.

- [Skills](https://learn.chatgpt.com/docs/build-skills), [project instructions](https://learn.chatgpt.com/docs/agent-configuration/agents-md), and [subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents)
- [Build plugins](https://developers.openai.com/plugins), [plugin skill conventions](https://developers.openai.com/plugins/build/skills), and [OpenAI prompting best practices](https://learn.chatgpt.com/guides/best-practices)
