---
name: git
description: Use git safely in this workspace with the right commit author. Load before any git command that writes (commit, merge, rebase, cherry-pick, revert, am, tag, push, clone, init, worktree add), when a commit fails for lack of an identity, when a commit shows the wrong author or email or an unverified signature, or when changing ~/.gitconfig or ~/.config/git/.
---

# Git in this workspace

Two identities, work and personal, live on one machine. A commit under the
wrong one is the failure to prevent.

## Before the first commit in a checkout

```sh
scripts/git-identity.py <checkout>   # from the workspace root
```

`N ok` means go ahead. Anything else means stop and fix the cause:

| Status | Meaning | Do |
|---|---|---|
| `WRONG` | git would use the other identity | Find the source with `git config --show-origin --get-regexp '^user\.'` |
| `MISSING` | no rule gives this repo an identity | Add the remote, or add a rule for its owner (ask first) |
| `COMMIT` | an unpushed commit already has the wrong one | Show the commits and ask before rewriting |
| `unmapped` | an owner with no rule, but an email resolves | Confirm with the user which identity applies |

Never get a commit through by setting `user.name` or `user.email` (local or
global), `--author`, `-c user.email=`, `GIT_AUTHOR_*` or `GIT_COMMITTER_*`, or
by turning signing off.

## How ~/.gitconfig picks the identity

| File | Holds |
|---|---|
| `~/.gitconfig` | includes and `includeIf` rules only; no name or email |
| `~/.config/git/.gitconfig` | shared settings, `gh` credential helper, signing on |
| `~/.config/git/personal.gitconfig` | personal name, email, signing key |
| `~/.config/git/work.gitconfig` | work name, email, signing key |
| `~/.config/git/{aliases,fzf,delta}` | aliases and pager |

The rules, set out in `docs/git-identity.md`:

1. `user.useConfigOnly = true`: git never guesses an author.
2. `includeIf "gitdir:..."` gives directory defaults (dotfiles, third-party
   repos in the cache).
3. `includeIf "hasconfig:remote.*.url:..."` picks by remote owner, wherever the
   checkout is. The work rules come last, so a fork with a work upstream is work.

Confirm the machine matches before relying on this: `git config --global
--get-regexp '^includeif\.hasconfig'` prints nothing if the owner rules are not
installed.

Traps when reading or editing these files:

- `gitdir:~/workspace` without a trailing `/` matches nothing below it.
- `gitdir:` matches the git directory, not the folder you are in. A linked
  worktree's git directory is inside its parent repo.
- Later includes win. A repo's own `.git/config` beats all of them.
- `hasconfig:` needs a URL pattern per form (`https://`, `git@`, `ssh://`) and
  its included file must not define a remote URL.
- A repo with no remote yet has no identity. Add the remote before committing.

Editing `~/.gitconfig` or `~/.config/git/` changes the user's machine: show the
diff, get approval, back up the file, then run `scripts/git-identity.py`.

## Working practice

- **Where:** never commit in `repos/` or `_archive/`. Get a working copy with
  `scripts/repo-copy.py`; sync the cache with `scripts/repo-sync.py`.
- **Transport:** HTTPS with `gh` credentials. For a one-off setting layer it with
  `GIT_CONFIG_COUNT`; never replace `GIT_CONFIG_GLOBAL`, which drops identity
  and signing.
- **Branches:** branch before committing when on the default branch.
- **Commits:** commit or push only when asked. Stage named paths and read
  `git diff --staged` first. Messages follow the `commit-messages` skill.
- **Signing:** commits and tags are SSH-signed. Verify with
  `git log --format='%h %ae %G?'`; `G` is good.
- **Pushing:** never `--force` or `-f`. After an agreed rewrite use
  `--force-with-lease --force-if-includes` (alias `pf`).
- **Destructive commands** (`reset --hard`, `clean -fd`, `branch -D`, `stash
  drop`, the `gone` alias): look at what would be lost and ask first.
- **Before rewriting history:** make a `backup/<branch>` ref, and rewrite only
  unpushed commits unless the user says otherwise.
