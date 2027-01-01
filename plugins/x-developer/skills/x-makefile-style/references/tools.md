# Tools

## Built into Make

| Command | Use |
|---|---|
| `make -n target` | Print commands without running them. Lines with `$(MAKE)` or `+` still run |
| `make -d target` / `make --debug=b target` | Why a target was or was not rebuilt |
| `make -p -n` | Dump rules and variable values |
| `make -B target` | Rebuild regardless of timestamps |
| `make -j4 target` | Expose missing dependencies (a pass does not prove there are none) |
| `--warn-undefined-variables` | Catch misspelled variable names |

`$(shell ...)` and `:=` assignments are evaluated even under `-n`.

## Third-party (not installed or run while writing this skill)

| Tool | What it offers | Source |
|---|---|---|
| checkmake | Linter, for example for missing `.PHONY` | https://github.com/checkmake/checkmake |
| mbake | Formatter and validator | https://github.com/EbodShojaei/bake |
| ShellCheck | Checks the scripts, not the recipes | https://www.shellcheck.net |

Ask before installing one, and try it on a copy first if it rewrites files.

_Created using Anthropic Claude._
