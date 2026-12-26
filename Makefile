# Every workflow task has a target here, so it also runs without GitHub.
.DEFAULT_GOAL := check

# uv locally; pipx is what GitHub runners have. Both read the inline dependencies.
RUN_PY := $(shell command -v uv >/dev/null && echo uv run || echo pipx run)
BASE_URL ?= https://example.com/skills

## check: every skill check
check: check-skills quick-validate
.PHONY: check

## check-skills: specification check
check-skills:
	$(RUN_PY) scripts/check-skills.py
.PHONY: check-skills

## quick-validate: Anthropic's validator
quick-validate:
	scripts/quick-validate.sh
.PHONY: quick-validate

## build: discovery index and catalog from HEAD, into dist/ and site/
build:
	npm ci --ignore-scripts
	node scripts/build-discovery-index.mjs $(BASE_URL)
.PHONY: build

## publish: release dist/ (dry run unless PUBLISH=1)
publish:
	scripts/publish-release.sh
.PHONY: publish

## help: list targets
help:
	@grep -E '^## ' $(MAKEFILE_LIST) | sed 's/^## /  /'
.PHONY: help

## marketplace: build the local marketplace CLI in bin/
marketplace:
	go build -o bin/agent-plugin-marketplace ./cmd/agent-plugin-marketplace
.PHONY: marketplace

## marketplace-test: run the marketplace tests and Go vet
marketplace-test:
	go test ./...
	go vet ./...
.PHONY: marketplace-test
