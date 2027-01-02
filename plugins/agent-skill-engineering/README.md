# Agent skill engineering

Choose the workflow that matches the task.

- Use `/agent-skill-engineering:agent-context-engineering` to design or
  review instructions, skills, agents, hooks and plugins. For example,
  ask why a nested AGENTS.md rule is missing from the active context.
- Use `/agent-skill-engineering:skill-migration` with a local skill path to
  plan or audit an import into the agent-skills repository.

Delegate a read-only review to `agent-skill-engineering:skill-reviewer`.
It selects the relevant guide and reports evidence and unverified behavior.
Both skills are available separately. The platform guidance covers Claude
Code and Codex. This marketplace package installs through Claude Code.

The inspector runs anywhere with Node 22+. Applying changes requires a
trusted agent-skills clone with the migration Make targets and locked npm
dependencies. The workflow defaults to a dry run and never publishes.
