---
name: lint
argument-hint: "[file-or-directory]"
description: Check Argo manifests (Application, ApplicationSet, AppProject, Workflow, WorkflowTemplate, CronWorkflow, Rollout, AnalysisTemplate, Sensor, EventSource, EventBus) for risky settings and missed best practices. Use when reviewing or writing Argo YAML.
metadata:
  short_description: Review Argo manifests for risky settings and configuration errors.
  category: Platform
---

Standalone installs do not include the Argo confirmation hook.
For a standalone client without variable expansion, use the scripts directory beside this SKILL.md.

Lint: $ARGUMENTS (default: the Argo manifests changed in this repository)

1. Run `uv run --script "${CLAUDE_PLUGIN_ROOT}/scripts/argo-lint.py" <paths>`. Without uv, use `python3` (needs PyYAML).
2. Helm templates are not YAML: render first into a temporary directory outside the checkout and lint the output.
3. Also run the project's own validator where installed (`argo lint` for Workflows).
4. The linter is heuristic. Judge each finding against the manifest's purpose, then report what to change and why. Edit only if asked.
