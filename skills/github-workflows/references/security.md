# Workflow security

Primary source: [GitHub secure use reference](https://docs.github.com/en/actions/reference/security/secure-use).

## Permissions and credentials

- Default the workflow to `contents: read` and grant more per job.
- Prefer OIDC to stored cloud keys. Scope secrets to an environment.
- Set `persist-credentials: false` on checkout unless the job pushes.

## Untrusted input

Titles, branch names, bodies and commit messages are attacker-controlled.
Never expand them inside `run:`.

```yaml
- env:
    TITLE: ${{ github.event.pull_request.title }}
  run: scripts/check-title.sh
```

Be very wary of `pull_request_target` and `workflow_run`: they run with the
base repository's permissions. Never check out and execute a pull request's
code under them.

## Pinning

- A tag or branch can be moved. Pin to a full commit SHA and comment the version.
- Alternatively use a
  [workflow dependency lockfile](https://docs.github.com/en/actions/concepts/security/workflow-dependency-lockfiles)
  (`gh actions-lock`, `.github/workflows/actions.lock`). It does not pin
  reusable workflows, so pin those by SHA.
- Look versions up when you write them. Do not rely on memory.
- Let Dependabot propose updates, and review them.

## Supply chain

Downloads in scripts need a pinned version and, where offered, a checksum.
Do not pipe a remote script into a shell.
