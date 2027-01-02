# Project state (2026-12-29)

- Active but low volume: default branch `master`, last commit 2026-12-15, 23 commits since 2025-12-29 of 509 total. 38 open issues and PRs. Not archived.
- No current releases. The only GitHub release is v1.1.15 (2021-07); newest tag by date is v2.5.1 (2022-05). `VERSION` says v2.2.1 and `package.json` says 1.0.0. None of these describe master. Use commit SHAs.
- Recent work: React 19 upgrade (2026-05, breaking), react-form replaced by a compat layer, pnpm migration (2026-06), Rules-of-React cleanup, new dropdown/split button, DataLoader Suspense fix.
- Consumers lag differently: see `consumers.md`.
- Dependabot PRs are auto-approved and auto-merge enabled by workflow.

Recheck:

```bash
gh api repos/argoproj/argo-ui --jq '{pushed_at,archived,open_issues_count}'
gh api 'repos/argoproj/argo-ui/commits?per_page=10' --jq '.[] | .sha[0:7]+" "+.commit.committer.date[0:10]+" "+(.commit.message|split("\n")[0])'
```
