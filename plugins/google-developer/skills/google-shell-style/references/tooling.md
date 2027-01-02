# Tooling

Not part of the Google guide, apart from its recommendation to use ShellCheck. Versions are the
latest releases on 2026-12-24.

| Tool | Version | Job | Install (macOS) |
|---|---|---|---|
| [ShellCheck](https://github.com/koalaman/shellcheck) | 0.12.0 | Find bugs | `brew install shellcheck` |
| [shfmt](https://github.com/mvdan/sh) | 3.15.0 | Format | `brew install shfmt` |
| [bats-core](https://github.com/bats-core/bats-core) | 1.14.0 | Test | `brew install bats-core` |

Pin versions in CI (`mise`, a container tag or a checksum) so that a new release cannot break a
build without a change in the repository.

## ShellCheck

```bash
shellcheck --external-sources bin/my_script lib/*.sh
```

[assets/.shellcheckrc](../assets/.shellcheckrc) turns on optional checks that match the guide,
such as `require-double-brackets` and `require-variable-braces`. `shellcheck --list-optional`
shows the rest. Silence one finding with a directive on the line above, and say why:

```bash
# shellcheck disable=SC2086  # word splitting is wanted: flags from the user
```

## shfmt

```bash
shfmt -d -i 2 -ci -bn .   # show differences (CI)
shfmt -w -i 2 -ci -bn .   # rewrite files
```

shfmt's manual describes `-i 2 -ci -bn` as closely resembling Google's style. Put the same
settings in [assets/.editorconfig](../assets/.editorconfig) and run plain `shfmt -d .`. Choose one
way: **any parser or printer flag makes shfmt ignore EditorConfig files.**

shfmt does not enforce line length, naming or comments.

## bats

```bash
#!/usr/bin/env bats

@test "prints help and succeeds" {
  run ./bin/my_script -h
  [ "$status" -eq 0 ]
  [[ "$output" == *"Usage:"* ]]
}

@test "fails without a directory" {
  run ./bin/my_script
  [ "$status" -ne 0 ]
}
```

Test scripts by running them. The guide ends a script with `main "$@"`, so put functions that need
unit tests in a library and source that.

## Makefile

So that everything CI does also runs locally. `shfmt -f` lists shell files by extension or
shebang, which includes scripts without `.sh`.

```makefile
SHELL_FILES := $(shell shfmt -f .)

.PHONY: lint format test check

lint: ## ShellCheck, formatting and line length
	shellcheck --external-sources $(SHELL_FILES)
	shfmt -d $(SHELL_FILES)
	awk 'length > 80 { print FILENAME ":" FNR ": over 80 columns"; bad = 1 } \
	  END { exit bad }' $(SHELL_FILES)

format: ## Rewrite files in place
	shfmt -w $(SHELL_FILES)

test: ## Run the bats tests
	bats test/

check: lint test ## Everything CI runs
```

Recipe lines must start with a tab. The line-length check also reports the long paths and URLs the
guide allows; move them into variables on their own line, or filter them out.

## CI and pre-commit

Run `make check` in the pipeline instead of repeating the commands there. Community pre-commit
hooks exist for ShellCheck and shfmt; review and pin whichever you adopt.
