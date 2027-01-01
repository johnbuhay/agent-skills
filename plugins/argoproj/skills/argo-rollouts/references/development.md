# Developing and contributing

Upstream: `docs/CONTRIBUTING.md`, `Makefile`, `docs/releasing.md`,
`.github/pull_request_template.md`.

## Layout

| Path | Content |
| --- | --- |
| `cmd/rollouts-controller`, `cmd/kubectl-argo-rollouts` | binaries |
| `pkg/apis/rollouts/v1alpha1`, `.../validation` | CRD types and validation |
| `rollout/` | Rollout reconciler: `canary.go`, `bluegreen.go`, `sync.go`, `stages.go`, `trafficrouting/`, `steps/` |
| `analysis/`, `experiments/`, `service/`, `ingress/`, `rolloutplugin/` | other controllers |
| `metricproviders/`, `metric/` | analysis providers and plugin interfaces |
| `controller/` | wiring, leader election, metrics |
| `utils/` | defaults, conditions, replica math, Istio helpers |
| `pkg/kubectl-argo-rollouts/`, `server/`, `ui/` | CLI and dashboard |
| `manifests/`, `docs/`, `examples/`, `test/e2e/`, `hack/` | install, docs, samples, tests, codegen |

## Setup

Go (version in `go.mod`), docker, kubectl, kustomize 4.5.5 or later (unit tests
need it), golangci-lint, protoc, pnpm (UI), k3d recommended.

## Build, test, generate

| Command | Does |
| --- | --- |
| `make controller` | controller binary into `dist/` |
| `make plugin` | CLI with embedded UI |
| `make image` | controller image (`DEV_IMAGE=true` for fast local builds) |
| `make test`, `make test-unit`, `make test-kustomize` | tests |
| `make lint` | `golangci-lint run --fix` (modifies files) |
| `make install-tools-local`, `make codegen` | tools; regenerate protos, clients, CRDs, mocks, manifests, docs |
| `make manifests`, `make docs` | manifests or docs only |
| `make precheckin` | test and lint |

Run the controller against a **disposable** cluster; it acts on whatever your
kubeconfig points at.

```bash
k3d cluster create
kubectl create ns argo-rollouts
kubectl apply --server-side -k manifests/crds
go run ./cmd/rollouts-controller/main.go
```

End to end:

```bash
kubectl apply --server-side -f test/e2e/crds
make setup-e2e      # needed for step-plugin and RolloutPlugin suites
make start-e2e      # one terminal
make test-e2e E2E_TEST_OPTIONS="-run 'TestCanarySuite' -testify.m 'TestName'"
```

UI: `kubectl argo rollouts dashboard --root-path ''`, then `cd ui && pnpm install
&& pnpm start` (port 3101).

## Changing things

- API field: edit `types.go` and validation, `make codegen`, commit the generated
  output, document it.
- Defaults live in `utils/defaults`.
- Flags are in `cmd/rollouts-controller/main.go`; the flag reference is generated.
- Behaviour changes: unit tests beside the code (`rollout/*_test.go` use fake
  clients) and an e2e test where traffic or timing matters.

## Contribution rules

- PR title is a Conventional Commit with an issue number, for example
  `fix(controller): ... Fixes #1234`; allowed types and scopes are in
  `.github/workflows/pr-title-check.yml`.
- Commits need a DCO sign-off (`git commit -s`).
- Features need tests, docs, and an upgrade note if behaviour changes; large ones
  need a proposal under `docs/proposals/`. Merge before the release candidate date.
- No new built-in traffic routers or metric providers: write a plugin. Start from
  the `argoproj-labs` sample plugins; `make build-sample-*-plugin-debug` builds
  local samples.
- Cherry-picks go to `release-X.Y` branches; releases use
  `hack/trigger-release.sh` (maintainers).
- The PR template has a checkbox disclosing LLM or agent use; you remain
  responsible for the code.
