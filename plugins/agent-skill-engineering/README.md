# Agent skill engineering

Use `/agent-skill-engineering:skill-migration` with a local skill path.
Ask `agent-skill-engineering:skill-reviewer` for a read-only review of
the source, resulting diff and validation evidence.

The inspector runs anywhere with Node 22+. Applying changes requires a
trusted agent-skills clone with the migration Make targets and locked npm
dependencies. The workflow defaults to a dry run and never publishes.
