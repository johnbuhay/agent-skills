# Tooling

Not part of the Google guide, apart from its suggestion to validate with the W3C tools. Versions
are the latest on the npm registry on 2026-12-24. The configs in `assets/` were written from each
tool's published source and **have not been run**; try them on the project before enforcing them.

| Tool | Version | Job | Node |
|---|---|---|---|
| [Prettier](https://prettier.io) | 3.10.3 | Format HTML, CSS, SCSS | 14+ |
| [Stylelint](https://stylelint.io) | 18.3.0 | Lint CSS | 22.22.2+, 24.15+ or 26+ |
| stylelint-config-standard | 41.1.0 | Base rules | as Stylelint |
| stylelint-order | 9.0.0 | Declaration order | 20.19+ |
| [html-validate](https://html-validate.org) | 11.30.0 | Offline HTML lint | 22.22+ or 24.8+ |
| [vnu-jar](https://github.com/validator/validator) (Nu checker) | 26.12.22 | Conformance, HTML and CSS; needs Java | |
| [axe-core CLI](https://github.com/dequelabs/axe-core-npm) | 4.14.1 | Accessibility checks in a browser | 22.12+ |

```bash
npm install --save-dev --save-exact prettier stylelint stylelint-config-standard \
  stylelint-order html-validate vnu-jar
npx prettier --check '**/*.{html,css,scss}'
npx stylelint '**/*.css'
npx html-validate '**/*.html'
java -jar node_modules/vnu-jar/build/dist/vnu.jar --skip-non-html public/
```

Copy from `assets/`: `.editorconfig`, `.prettierrc.json`, `.stylelintrc.json`,
`.htmlvalidate.json`. For SCSS, extend `stylelint-config-standard-scss` as well (not checked here).
Exclude built and vendored files.

## Where the tools differ from the guide

- **Prettier** lowercases hex colours and `doctype`, adds leading zeros, and (with the override)
  uses single quotes in CSS. It adds ` />` to void elements and has no option to stop it. It does
  not shorten hex colours, omit optional tags, sort declarations or create shorthands.
- **stylelint-config-standard** quotes `url()`; the config here sets `function-url-quotes` to
  `never`. It also enforces rules the guide does not mention (modern colour notation, range media
  queries, kebab-case custom properties); turn off what the project does not want.
- **Stylelint** core has had no whitespace rules since version 16; leave layout to Prettier.
- **html-validate:recommended** requires end tags and `tbody`, an uppercase doctype and void
  elements without `/>`. The config turns the first two off, asks for a lowercase doctype, and
  accepts Prettier's `/>` through the `html-validate:prettier` preset.

## Rules no tool here checks

Meaningful class names, semantic element choice, useful `alt` text, separation of concerns beyond
inline styles, comments and `TODO` format. Review these by hand.

## pre-commit and CI

Run the same pinned commands. With local hooks, pre-commit uses the versions in `package.json`:

```yaml
repos:
  - repo: local
    hooks:
      - {id: prettier, name: prettier, language: system, entry: npx --no-install prettier --check,
         types_or: [html, css, scss]}
      - {id: stylelint, name: stylelint, language: system, entry: npx --no-install stylelint,
         types: [css]}
      - {id: html-validate, name: html-validate, language: system,
         entry: npx --no-install html-validate, types: [html]}
```

Template languages (Django, Angular, Vue) need their own parser or plugin; do not run plain HTML
checks on unrendered templates.
