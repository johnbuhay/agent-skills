# Provenance

Researched 2026-12-25 through a fetching agent; parts of the spec and GitHub page were read only
in part or as summaries.

## Sources

- <https://yaml.org/spec/1.2.2/>
- <https://yamllint.readthedocs.io/en/stable/rules.html>
- <https://yamllint.readthedocs.io/en/stable/configuration.html>
- <https://kubernetes.io/blog/2025/11/25/configuration-good-practices/>
- <https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax>

## From our own knowledge, not those pages

Most of the precedence, core and review rules, the base-60 and Helm notes, and tool commands.

## Tested, macOS

PyYAML (1.1) and yq 4.55.1: `no`, `on`, `010`, `22:30`, `1.20`, `1e3`, `~`, duplicate keys (PyYAML
keeps the last; yq keeps both) and `assets/example.yaml`.

## Not verified

yamllint is not installed, so `assets/.yamllint.yaml` was only parsed, not run. Kubernetes, Helm
and GitHub Actions behaviour was not exercised.
