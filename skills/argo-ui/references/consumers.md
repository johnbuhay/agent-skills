# Contents and consumers

## What is in the repo

| Path | Contents |
|---|---|
| `src/index.ts` | Exports components, context, `models` (Kubernetes types) |
| `src/components/` | Page, Layout, TopBar, Tabs, SlidingPanel, DropDown, AnchoredDropdown, DropDownMenu, SplitButton, Checkbox, Select, Autocomplete, form-field, `form/compat` (`ReactForm`, hooks replacement for react-form), DataLoader, notifications, popup, Tooltip, HelpIcon, LogsViewer, Ticker, Duration, NavigationManager, SlideContents, MockupList |
| `src/context.tsx` | `AppContextReact` (router history, popup and notification APIs) |
| `src/styles/`, `src/assets/` | SCSS theme, argo icon font, fonts, images, favicons |
| `v2/` | `components/`, `shared/` (theme context, keypress), `utils/`, own Storybook. No separate package.json |
| `stories/` | Storybook stories for `src` |

## Consumers at latest releases

| Project | argo-ui pin | React | Package manager |
|---|---|---|---|
| argo-cd v3.6.7 | f941b0a (2026-08-20) | 19 | pnpm |
| argo-rollouts v1.11.0 | 5ff344a (2023-10-28) | 17 | pnpm |
| argo-workflows v4.1.8 | 54f36c7 (2024-10-12) | 18 | yarn |

Master differs: argo-cd master pins 5ba1b33. Read `ui/package.json` of the branch you work on.

All declare `"argo-ui": "git+https://github.com/argoproj/argo-ui.git#<sha>"`.

How they use it:

- argo-cd: heavy use of `argo-ui` and `argo-ui/v2`. Its ESLint config rejects `DataLoader` imports in new code in favour of `useQuery`. Jest must transform `argo-ui` (`transformIgnorePatterns`).
- argo-workflows: mostly deep imports such as `argo-ui/src/components/page/page`; webpack copies `node_modules/argo-ui/src/assets`.
- argo-rollouts: little TypeScript import; uses `v2/styles/colors`, the argo icon SCSS and copied assets.

## Bump the pin (consumer repo, mutates lockfile)

```bash
cd argo-cd/ui      # pnpm
pnpm add git+https://github.com/argoproj/argo-ui.git#<sha>
git diff package.json pnpm-lock.yaml
pnpm lint && pnpm test && pnpm build
```

For argo-workflows use `yarn add` with the same URL, then `yarn lint && yarn test && yarn build`. For argo-rollouts use pnpm, then `pnpm test && pnpm build`.

Omitting `#<sha>` takes the latest master. Peer dependencies are `react`, `react-dom` and `@types/react` ^19, `react-router-dom` ^5, so bumping past d6e2c38 in a React 17 or 18 consumer is a React upgrade.
