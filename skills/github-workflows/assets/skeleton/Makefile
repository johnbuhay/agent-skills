# Every CI job has a target here, so it also runs without GitHub.
.DEFAULT_GOAL := lint

## lint: shellcheck the scripts
lint:
	scripts/lint.sh
.PHONY: lint

## help: list targets
help:
	@grep -E '^## ' $(MAKEFILE_LIST) | sed 's/^## /  /'
.PHONY: help
