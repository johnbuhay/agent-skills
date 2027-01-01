---
name: diagnose
description: Read-only health check and diagnosis of the Argo installation in a cluster. Use when asked to check Argo health, triage a cluster, or find why an application, workflow, rollout or event pipeline is unhealthy.
argument-hint: "[kube-context] [namespace] [object]"
---

Diagnose: $ARGUMENTS

1. Confirm which kube context and namespace to use. If not given, show the current context and say you are using it.
2. Run the snapshot (read-only):
   `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/argo-triage.py" [--context C] [-n NS] [--only cd|workflows|rollouts|events|pods]`
3. For each problem that matters, load the project's skill (`argoproj:argo-cd`, `argoproj:argo-workflows`, `argoproj:argo-rollouts`, `argoproj:argo-events`) and follow its `references/troubleshooting.md`.
4. Report: what is broken, evidence, most likely cause, confidence, and the next step. Change nothing without approval.
