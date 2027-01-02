# Development and contributing

## Setup

Node 20 (`.nvmrc`), pnpm (`packageManager` pnpm@10.28.1; a preinstall hook rejects other managers).

```bash
pnpm install
pnpm start          # Storybook 8 for src, port 6006
pnpm start-v2       # Storybook for v2, port 6006
```

## Checks

CI (`.github/workflows/build-v1.yml`) runs, in order:

```bash
pnpm install
pnpm deduplicate
pnpm build          # static Storybook to dist/storybook
pnpm lint           # eslint, .tsx only
pnpm tsc -p tsconfig.json     # or: pnpm typecheck
pnpm test --ci --runInBand    # jest with ts-jest, coverage on
```

`build-docs.yml` also runs `pnpm build-v2`. Single test: `pnpm test src/components/tooltip`. `tsconfig.json` excludes tests and stories from type-checking.

Icons: add SVG to `src/styles/icons/`, then `pnpm utils:icons`. It deletes and regenerates `src/assets/fonts/*` and `src/styles/argo-icon.scss`; commit the result.

## Link into a consumer

pnpm link (argo-cd `docs/developer-guide/dependencies.md`), with sibling checkouts:

```bash
cd argo-ui && pnpm install && pnpm link
cd ../argo-cd/ui && pnpm link argo-ui
pnpm start          # webpack dev server
```

yalc (argo-ui README), copies instead of symlinking:

```bash
npm i -g yalc               # global install
cd argo-ui && yalc publish
cd ../argo-cd/ui && yalc add argo-ui
# after further edits, in argo-ui:
yalc push
# restore:
cd ../argo-cd/ui && yalc remove argo-ui && pnpm install
```

Before committing in the consumer, `git status` and revert link or `.yalc` changes in `package.json`, lockfile and workspace file.

A symlinked checkout has its own `node_modules`, which can load a second React. Use yalc if you see invalid hook call errors.

## Contribution flow

1. Fork, branch from `master`.
2. Change component plus story and test.
3. Verify in Storybook and in the consumer.
4. Open a PR; PR titles in history use `feat:`, `fix:`, `chore:`, with `!` for breaking.
5. After merge, open the pin bump PR in each consumer that needs it.

The repo has no CONTRIBUTING file; signing commits off (`git commit -s`) follows the usual Argo DCO practice.
