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

## check-plugins: validate the marketplace and exercise packaged plugins
check-plugins: check-plugin-drift check-plugin-versions check-manifests check-packaging
	python3 -B scripts/check-plugins.py
.PHONY: check-plugins

## build-plugins: generate committed marketplace files
build-plugins:
	node scripts/build-plugins.mjs

## check-plugin-drift: compare generated content and executable bits
check-plugin-drift:
	node scripts/build-plugins.mjs --check

## check-agents: validate standalone agents and required skills
check-agents:
	node --test --test-name-pattern='^agents:' scripts/test-packages.mjs

## check-plugin-versions: require increases for changed packages
check-plugin-versions:
	node scripts/check-versions.mjs

check-manifests check-packaging check-catalogs:
	node --test --test-name-pattern='^$(@:check-%=%):' scripts/test-packages.mjs

.PHONY: check-manifests check-packaging check-catalogs check-plugin-versions

## check-standalone: verify standalone definitions and isolated installs
check-standalone: check-skills check-agents
	node --test --test-name-pattern='^skills:' scripts/test-packages.mjs

## build-catalog: preview all four catalogs from the working tree
build-catalog:
	node scripts/catalog.mjs

## install-agent: install AGENT and required skills under DEST (default ~/.claude)
install-agent:
	node scripts/install.mjs agents "$$AGENT"

## install-skill: install SKILL with its resources under DEST (default ~/.claude)
install-skill:
	node scripts/install.mjs skills "$$SKILL"

## check-all: standalone validators, drift checks and packaged tests
check-all: check-standalone quick-validate check-plugins check-catalogs build-catalog

.PHONY: build-plugins check-plugin-drift check-agents check-standalone build-catalog
.PHONY: install-agent install-skill check-all
