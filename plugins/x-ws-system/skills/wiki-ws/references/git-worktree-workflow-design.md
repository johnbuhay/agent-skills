# Git worktree workflow design

A git worktree lets one repository check out several branches at once, each in its own directory, sharing a single object store — the right tool for working on more than one branch of the same repo without clone duplication or stash juggling.

## Key ideas

- A worktree is cheap precisely because it shares the parent repository's object database; it is not a copy of the repo, so deleting or losing a worktree directory does not delete history, but losing the parent does.
- Naming worktrees predictably (repo plus branch or topic) turns "which directory is which branch" into something `ls` answers, instead of something only `git branch` or memory can answer.
- A worktree should be populated from a local cache or canonical checkout, not created ad hoc from whatever happens to be on disk, so every worktree starts from the same known state.
- Stale worktrees accumulate the same way stale branches do; a worktree whose branch has merged is exactly as safe to remove as the branch itself, and a tool that automates that removal should check for unmerged or uncommitted work first, the same way branch deletion does.
- Worktrees solve the "I need to look at main while I have uncommitted changes on a feature branch" problem without `git stash`, which matters because stash is easy to forget about and awkward to apply onto the wrong branch.

## How to apply

1. Create worktrees from the repo cache or canonical checkout, not by hand-cloning or copying a working directory that might carry uncommitted state.
2. Adopt one naming scheme for worktree directories (for example `<repo>--<branch-or-topic>`) and keep it consistent so tooling can list and clean them up mechanically.
3. Before removing a worktree, check for uncommitted changes and for commits that exist only on its branch; surface both rather than silently discarding them.
4. Periodically clean up worktrees whose branch has merged, the same way merged local branches get pruned — this is routine maintenance, not a special case.

## Watch out for

- Deleting a worktree directory directly with `rm -rf` instead of `git worktree remove`: git still tracks it as administered, and the stale metadata causes confusing errors later.
- Checking out the same branch in two worktrees at once, which git refuses — a workflow that assumes it can leads to confusing failures right when the user is trying to move fast.
- Treating a worktree as disposable scratch space for experiments that are actually meant to be kept; if the work matters, it still needs the same commit discipline as the primary checkout.

## Related

- [repo-cache-and-mirroring-strategy](repo-cache-and-mirroring-strategy.md)
- [workspace-layout-and-naming-conventions](workspace-layout-and-naming-conventions.md)
- [dry-run-first-and-safe-automation](dry-run-first-and-safe-automation.md)

## Sources

- *Pro Git*, Scott Chacon and Ben Straub (free-to-read, Apache 2.0 licensed; cited here as a reference work, not as a source needing the restricted-copyright treatment the other pages require) — the worktree and branch model underlying this page's claims.
- Kief Morris, *Infrastructure as Code* (2nd ed., O'Reilly) — reproducibility of a working environment from a declared source, applied here to how a worktree should be populated.

_Created using Anthropic Claude._
