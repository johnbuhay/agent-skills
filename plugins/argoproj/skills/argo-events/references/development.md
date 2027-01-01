# Contributing to argoproj/argo-events

Read `CONTRIBUTING.md`, `docs/developer_guide.md`, `docs/backporting-fixes.md`.

## Layout

| Path | Content |
|---|---|
| `cmd/` | single binary: `controller`, `eventsource-service`, `sensor-service`, `webhook-service`, `lint` subcommands (`cmd/commands/`) |
| `pkg/apis/events/v1alpha1/` | CRD types (edit here, then codegen) |
| `pkg/reconciler/` | controllers, EventBus installers, validation (`*/validate.go`) |
| `pkg/eventsources/sources/<type>/` | `start.go`, `validate.go`, `types.go` per source |
| `pkg/sensors/` | listener, dependencies (filters, transform), policy, `triggers/<type>/` |
| `pkg/eventbus/` | `jetstream/`, `kafka/`, `stan/` drivers |
| `pkg/metrics/` | Prometheus metrics |
| `manifests/`, `examples/`, `docs/`, `test/e2e/` | |

## Commands

```bash
make build            # linux binaries in dist/
make test             # unit tests, -race -short
make lint             # golangci-lint with --fix (edits files; runs go mod tidy)
make codegen          # protobuf, deepcopy, openapi, swagger, API docs, manifests
make manifests        # install YAML from kustomize
make image            # container image, loaded into kind/k3d/minikube if current
make start            # build and deploy to the CURRENT kube context (mutating)
make test-functional EventBusDriver=jetstream   # e2e; also stan, kafka
make TestXxx          # one e2e test
```

Check `kubectl config current-context` before `make start` or e2e: they deploy to it. Use a local k3d/kind/minikube cluster. Go version: `go.mod` (1.27.5 on `master`; the developer guide's figure lags). The Makefile needs `curl`, `docker` or podman, `gzip`, `go` and Python on PATH.

CI runs codegen (fails on any diff), unit tests, lint, and e2e on k3s for stan, jetstream and kafka.

## Adding a source or trigger

1. Add the type to `eventsource_types.go` or `sensor_types.go` and the type constant in `const.go`.
2. `make codegen`.
3. Implement under `pkg/eventsources/sources/<type>/` (interface in `pkg/eventsources/eventing.go`) and register in `GetEventingServers`; add to `RecreateStrategyEventSources` if only one replica may consume. For triggers implement `FetchResource`, `ApplyResourceParameters`, `Execute`, `ApplyPolicy` and register in `pkg/sensors/trigger.go`, with validation in `pkg/reconciler/sensor/validate.go`.
4. Add an example, docs page and `mkdocs.yml` entry, and tests.

Without changing the project, use the `generic` EventSource or `custom` trigger gRPC extension points.

## PRs and backports

- Open as draft until ready for review. New dependencies need justification (`CONTRIBUTING.md`).
- Fixes go to `master`, then label `cherry-pick/x.y` (for example `cherry-pick/1.9`); a bot opens the backport PR. Manual backports use the title `<title> (cherry-pick #<n> for x.y)` against `release-x.y`.
