# Developer tasks for this project. Run `make help` for the list.
# Written for GNU Make 3.81 (macOS /usr/bin/make) and newer, with bash.
# Recipes call one tool or one script file; logic lives in scripts/.

SHELL := /bin/bash
.DEFAULT_GOAL := help
.DELETE_ON_ERROR:
.SUFFIXES:
MAKEFLAGS += --no-builtin-rules --warn-undefined-variables

# Override on the command line, for example: make build OUT_DIR=dist
OUT_DIR ?= out
SHELLCHECK ?= shellcheck

SHELL_SCRIPTS := $(wildcard scripts/*.sh)
VERSION_STAMP := $(OUT_DIR)/version.txt

.PHONY: help
help: ## Show this help.
	@scripts/make-help.sh $(MAKEFILE_LIST)

.PHONY: all
all: check build ## Check, then build.

.PHONY: check
check: lint test ## Run everything that CI runs.

.PHONY: lint
lint: ## Lint the shell scripts.
	$(SHELLCHECK) $(SHELL_SCRIPTS)

.PHONY: test
test: ## Run the tests.
	scripts/test.sh

.PHONY: build
build: $(VERSION_STAMP) ## Build into OUT_DIR.

$(VERSION_STAMP): VERSION scripts/build.sh | $(OUT_DIR)
	scripts/build.sh VERSION $@

$(OUT_DIR):
	mkdir -p $@

# Remove named outputs only, so a wrong OUT_DIR cannot delete a tree.
.PHONY: clean
clean: ## Remove build outputs.
	rm -f -- $(VERSION_STAMP)
