---
name: tool-install
description: Decide whether a tool belongs in mise or Homebrew on this machine, then install, pin, move or remove it and keep mise.toml and the Brewfile in step. Use whenever the user asks to install, add, upgrade, pin, uninstall or move a CLI tool, language runtime, app or font, asks "mise or brew?", or when a task needs a tool that is not installed, even if they do not name either manager.
---

# tool-install

Decision D49 in `docs/decisions.md`. Each tool is managed by **one** of mise or Homebrew.

## Which one

**mise** (`mise.toml`) when the version matters:

- it affects a build, a CI result or a cluster (`terraform`, `terragrunt`, `kubectl`, `istioctl`, `aws`);
- it is a linter or formatter, where a new release changes what passes (`actionlint`, `shellcheck`);
- a project may need a different version from the global one (a local `mise.toml` overrides).

**Homebrew** (`Brewfile`) for the rest: everyday utilities where latest is fine, casks (apps and
fonts), libraries and system dependencies, and anything mise cannot provide.

CI or a teammate has to match the version: mise. Still unclear: ask.

## Versions

mise tools get an exact version. Accepted exceptions that stay `latest`: `steampipe`,
`aqua:grafana/gcx`, `container`. Do not add an exception without asking.

`scripts/mise-tools.py pin --yes` pins **every** `latest` entry, exceptions included, so pin a single
tool by editing its line in `mise.toml`.

## Add a tool

1. Check it is not already managed: `mise ls <tool>`, `brew list --versions <tool>`, `which -a <tool>`.
2. mise: add `tool = "x.y.z"` to `mise.toml` (`mise latest <tool>` gives the version), then
   `scripts/mise-tools.py install` (dry run), `install --yes`, and `scripts/mise-tools.py` for status.
3. Homebrew: `brew install <formula>`, then `scripts/brewfile.py` to see the difference and add the
   line. `dump --yes` rewrites the whole file from what is installed, so read the diff first.

## Remove or move a tool

Ask before uninstalling anything the user did not name.

1. For a move, install and verify the new copy first.
2. Homebrew: `brew uses --installed --include-build <formula>` shows dependants. Without
   `--include-build` it misses formulae built from source, and `brew uninstall` then refuses. Keep
   a formula something needs; do not use `--ignore-dependencies` unasked.
   `HOMEBREW_NO_AUTOREMOVE=1 brew uninstall <formula>` removes only the named formula.
3. Delete its line, and the comment above it, from `Brewfile`.
4. Verify: `which -a <tool>` lists no Homebrew path, and `<tool> --version` is the pinned one.

A mise tool is only found where mise is activated or its shims are on `PATH`. Before removing a
Homebrew copy, look for absolute `/opt/homebrew/bin/<tool>` paths in scripts and shell files, and
tell the user that GUI apps, cron and launchd jobs may no longer find it.

## Duplicates

```bash
comm -12 <(mise ls --json | jq -r 'keys[]' | sort) <(brew leaves | sed 's|.*/||' | sort)
```

This only matches identical names; check renamed ones by hand (`aws` is `awscli` in Homebrew, `go`
may be `go`, `python` is `python@x.y`). A Homebrew copy that another formula depends on is not a
duplicate to remove. Report duplicates; do not remove them unasked.
