---
name: pipx-repair
description: >
  Repair pipx-installed CLI tools (aws-sso-util, tg, hostnamegen, ...) that stopped working after
  Homebrew upgraded Python. Symptoms: `bad interpreter: .../pipx/venvs/PKG/bin/python: no such
  file or directory`, `pipx list` showing "invalid interpreter", or `pipx install PKG --force`
  crashing with FileNotFoundError on `venvs/PKG/bin/python`. Use when a pipx tool (especially
  `aws-sso-util login --all`) fails to start, or after a `brew upgrade` of python.
argument-hint: "[package ...]"
---

# /pipx-repair

Cause: `brew upgrade` replaced `python@3.N` with `python@3.N+1`. Each pipx venv under `~/.local/pipx/venvs/` still points at the removed interpreter, so the tool will not start. `pipx install --force` fails too, because it tries to use the broken venv before replacing it. First seen 2026-11-16 (Python 3.14 to 3.15, `aws-sso-util` 4.33.0).

Read-only checks are free to run. Removing a venv is not: confirm the package list with the user first.

## 1. Diagnose

```
pipx list                      # "invalid interpreter ... ⚠️" marks broken packages
which -a pipx python3
pipx list --json > "$SCRATCH/pipx-before.json"   # record versions, pins and injected packages first
```

If `pipx list` shows no warnings, this skill does not apply; run the failing command and read its real error instead.

## 2. Repair

For each broken package, or those named in the arguments:

```
rm -rf ~/.local/pipx/venvs/<pkg>   # only a venv that pipx list flagged as invalid
pipx install <pkg>                 # add --python/--pip-args or pipx inject if pipx-before.json shows them
```

This path is verified. `pipx reinstall-all` is what pipx itself suggests and fixes every broken package at once, but it has not been tried against a missing-interpreter failure here; use it if the user prefers, and fall back to the commands above if it errors.

Never touch a venv pipx did not flag.

### Editable and path-based installs

`pipx list --json` omits broken venvs, so read `~/.local/pipx/venvs/<pkg>/pipx_metadata.json` instead: `main_package.package_or_url` and `pip_args` say how it was installed. If `package_or_url` is a local path (often with `--editable`), a plain `pipx install <pkg>` is wrong; reinstall from that path. Check the path still exists. After the 2026-11-07 reorganization the old `github.com/...` clones live only in `_archive/`, which is frozen: do not point an install at it.

- Source is tracked in a cached repo: `scripts/repo-copy.py --worktree <topic> OWNER/NAME`, then `pipx install --editable worktrees/<repo>--<topic>/<subdir>` (verified for `tg`, 2026-11-16).
- Source exists only in `_archive/` (untracked): copy it out first (not `.venv`, not `__pycache__`), scan for secrets, place it per the layout table, then install from there (verified for `hostnamegen`, which needed a `README.md` added because its `pyproject.toml` referenced one).
- Match the original `pip_args` (`--editable`, `--force-reinstall`).

## 3. Verify

```
<tool> --version
aws-sso-util login --all           # for aws-sso-util: opens a browser device-code login
```

`aws-sso-util login` needs the user to approve in the browser; report the printed code and validity time, do not paste the full authorize URL into docs or notes.

## Known noise

- `Skipping uv ... since pipx needs uv>=0.9.17; using pip`: harmless. `mise upgrade uv` silences it, or set `PIPX_DEFAULT_BACKEND=pip`.
- If the install itself fails to build a dependency on the new Python, check whether the package supports it yet; as a fallback install with `--python /opt/homebrew/bin/python3.<older>` if that interpreter still exists.

## Environment notes

- Bash may deny a compound `mkdir && rsync && ls` command; run the steps separately, and if the copy out of `_archive/` is still denied, give the user the `rsync -a --exclude .venv --exclude __pycache__ <src>/ <dest>/` command to run with `!`.
- The session scratchpad may not exist yet; `mkdir -p` it before writing `pipx-before.json`.

## Keep this skill current

When a repair hits a new failure or a step is verified or disproved, update this file and add a line to `docs/progress.md`.
