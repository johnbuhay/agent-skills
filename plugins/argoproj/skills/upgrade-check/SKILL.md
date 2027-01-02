---
name: upgrade-check
argument-hint: "<project> [from-version] [to-version]"
description: Plan or review an upgrade of Argo CD, Workflows, Events, Rollouts or their argo-helm charts. Use when asked to upgrade, bump a chart or image, or assess breaking changes between Argo versions.
metadata:
  short_description: Check Argo releases and Helm charts for breaking changes before upgrading.
  category: Platform
---

Upgrade check: $ARGUMENTS

1. Find the installed version (controller image tag) and chart version (`helm list -A`, or the GitOps source). Ask if neither is available.
2. Find the current releases: `gh api "repos/argoproj/<project>/releases?per_page=15" --jq '.[] | [.tag_name, .published_at[:10], .prerelease] | @tsv'`. The skills carry a dated snapshot; do not rely on it for "latest".
3. Load the matching project skill (`argoproj:argo-cd`, `argoproj:argo-workflows`, `argoproj:argo-rollouts` or `argoproj:argo-events`) and `argoproj:argo-helm`; read `references/upgrading.md` where available. Read the upstream upgrade notes for **every** minor crossed, from the target tag, not only the endpoint.
4. Report: breaking changes that apply to this installation (check its manifests and values, do not list generic ones), CRD handling, order of steps, how to verify, and how to roll back including what cannot be rolled back.
