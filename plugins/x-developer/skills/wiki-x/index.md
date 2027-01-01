# wiki-x index

## Make

Google publishes no Makefile guide; these pages draw on GNU, POSIX and practitioner
sources.

- [make-purpose-and-interface](references/make-purpose-and-interface.md): A Makefile is the front door to a project: it names the tasks and knows which files are built from which.
- [make-targets-and-the-file-system](references/make-targets-and-the-file-system.md): Make decides what to do from file names and timestamps, so a rule that misdescribes files gives wrong results quietly.
- [make-recipes-and-shell](references/make-recipes-and-shell.md): Each recipe line is handed to its own shell, which makes short lines that call scripts the reliable form.
- [make-variables-and-overrides](references/make-variables-and-overrides.md): The assignment operator decides when a value is computed and who is allowed to change it.
- [make-portability-and-maintenance](references/make-portability-and-maintenance.md): Choose which Make you support, say so, and test with the oldest one.
- [make-vs-alternatives](references/make-vs-alternatives.md): Make is a dependency-graph build tool that happens to run shell; a task runner is a command list wearing a similar shape, and conflating them costs clarity either way.

## Terraform and Terragrunt

- [terraform-state-and-modules](references/terraform-state-and-modules.md): State is the record of what exists, so module boundaries and renames are design decisions.
- [terragrunt-shared-configuration](references/terragrunt-shared-configuration.md): Terragrunt removes repetition between roots, which also means one shared file can change many of them.
- [terragrunt-dry-and-live-repo-pattern](references/terragrunt-dry-and-live-repo-pattern.md): Keeping reusable modules and environment-specific configuration in separate repositories so logic and facts never tangle in the same file.

## YAML

House rules; no published style guide is used.

- [yaml-implicit-typing](references/yaml-implicit-typing.md): YAML parsers disagree about what unquoted text means, so quote anything whose type could be read two ways.
- [yaml-anchors-aliases-and-merge-keys](references/yaml-anchors-aliases-and-merge-keys.md): Three distinct, similar-looking reuse mechanisms that fail in different ways when misused.

## Cross-cutting

- [declarative-config-as-code](references/declarative-config-as-code.md): Makefiles, Terragrunt and YAML are three surfaces for the same discipline — describe a desired state, let a tool get there — and they inherit the same duplication and drift risks as code.

_Created using Anthropic Claude._
