# Tooling: modules, lint, build, CI, release

## Modules

- `go mod init github.com/<owner>/<repo>`; module path equals the repo URL.
- The `go` line in `go.mod` is the minimum language version; use a recent
  release and add a `toolchain` line only when needed. Check the installed
  version with `go version` before using newer features.
- `go mod tidy` before every commit; commit `go.sum`. CI fails if
  `go mod tidy` changes anything (`go mod tidy -diff`).
- Go-based dev tools (code generators like `sqlc`, `stringer`, `benchstat`)
  go in `go.mod` with `go get -tool <pkg>` and run with `go tool <name>`, so
  versions are pinned per repo.
- Linter binaries are better pinned outside the module (golangci-lint
  recommends its binary release). Use the repository’s tool manager locally
  and the official action in CI.
- Private modules: `GOPRIVATE=github.com/<org>/*` and HTTPS credentials from
  `gh`; never commit tokens into `.netrc` or config.
- Run `go fix ./...` after a Go upgrade to apply modernisations, and review
  the diff.

## golangci-lint v2

Extend the existing lint configuration or start with this example.

```yaml
version: "2"
linters:
  default: standard        # errcheck, govet, ineffassign, staticcheck, unused
  enable:
    - bodyclose
    - contextcheck
    - errorlint
    - gocritic
    - gosec
    - misspell
    - nilerr
    - noctx
    - perfsprint
    - prealloc
    - revive
    - rowserrcheck
    - sqlclosecheck
    - unconvert
    - unparam
    - usestdlibvars
    - wrapcheck          # optional: enforces wrapping at package boundaries
  settings:
    errcheck:
      exclude-functions:
        - fmt.Fprint
        - fmt.Fprintf
        - fmt.Fprintln
    revive:
      rules:
        - name: exported
  exclusions:
    presets: [comments, std-error-handling]
    rules:
      - path: _test\.go
        linters: [gosec, wrapcheck, unparam]
formatters:
  enable:
    - gofumpt
    - goimports
  settings:
    goimports:
      local-prefixes: [github.com/<owner>/<repo>]
```

- Fix lint findings rather than suppress them. A `//nolint:<linter> // reason`
  needs the specific linter and a reason.
- Turning on a linter in an existing repo: `--new-from-rev=origin/main` so only
  new code must comply, then pay down the rest.

## Makefile (or justfile) targets

```make
VERSION ?= $(shell git describe --tags --always --dirty 2>/dev/null || echo dev)
LDFLAGS := -s -w -X main.version=$(VERSION)

build:  ; go build -trimpath -ldflags "$(LDFLAGS)" -o bin/app ./cmd/app
test:   ; go test -race -shuffle=on -cover ./...
lint:   ; golangci-lint run
fmt:    ; golangci-lint fmt
vuln:   ; govulncheck ./...
tidy:   ; go mod tidy -diff
check: tidy lint test vuln
```

`make check` is what CI runs and what you run before saying "done".
`runtime/debug.ReadBuildInfo()` can supply version and VCS info instead of
ldflags.

## CI (GitHub Actions)

- `actions/setup-go` with `go-version-file: go.mod` (module cache built in),
  then `go mod tidy -diff`, `golangci/golangci-lint-action` (pinned version),
  `go test -race ./...`, `govulncheck`.
- Pin third-party actions by commit SHA; lint workflows with `actionlint`
  at a version pinned by the project.
- Cache is keyed on `go.sum`; do not cache `bin/`.

## Containers

- `ko build ./cmd/app` for pure-Go services: no Dockerfile, distroless base,
  reproducible, multi-arch, SBOM.
- Otherwise a multi-stage Dockerfile:

```dockerfile
FROM golang:<version> AS build
WORKDIR /src
COPY go.mod go.sum ./
RUN --mount=type=cache,target=/go/pkg/mod go mod download
COPY . .
RUN --mount=type=cache,target=/go/pkg/mod --mount=type=cache,target=/root/.cache/go-build \
    CGO_ENABLED=0 go build -trimpath -ldflags "-s -w" -o /out/app ./cmd/app

FROM gcr.io/distroless/static-debian12:nonroot
COPY --from=build /out/app /app
USER nonroot:nonroot
ENTRYPOINT ["/app"]
```

- `CGO_ENABLED=0` for static binaries unless a C dependency forces it. Build
  for `linux/amd64` and `linux/arm64` (Graviton nodes on EKS).
- Pin base images by digest in production.

## Releases

- `goreleaser` for CLIs: cross-compiled archives, checksums, Homebrew tap,
  SBOM, signing (cosign). Tag with semver (`v1.2.3`); release notes from
  Conventional Commits if the repository follows that convention.
- Libraries: semver tags; breaking change means `/v2` module path.

## Editor and local loop

- `gopls` drives the editor (VS Code Go extension). Enable `staticcheck` and
  `gofumpt` in gopls settings to match CI.
- `go doc pkg.Symbol` and `go doc -src` beat guessing an API; check the
  installed version's docs rather than memory.

_Created using Anthropic Claude._
