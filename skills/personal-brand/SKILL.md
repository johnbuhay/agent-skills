---
name: personal-brand
description: Coordinate John Buhay's Neo-Cassette identity across his portfolio, Skills directory, Helm Charts directory and GitHub profile when changing navigation, branding, content, artwork or cross-site interactions.
metadata:
  short_description: "Keep the Neo-Cassette identity consistent across John Buhay's sites and profile."
  category: "Design"
---

# John Buhay’s personal brand

Treat the three sites as one visitor journey across independently built projects. Locate sibling repositories from the workspace root. Read each affected repository's instructions and check its working tree before editing. Preserve local drafts and unrelated changes.

## Coordinate changes

- Map the requested change to every affected surface. For shared behavior, agree on one reference implementation, apply it across all three builds and compare rendered results. For page-specific artwork, keep the other sites intact and check the shared visual language.
- Portfolio lives in `johnbuhay.github.io` at `/`. Astro's `src/Layout.astro` wraps all pages including MDX articles. Keep the track-only background and correctly staggered 400 m starts. John's events are 400 m, 800 m and 1600 m.
- Skills lives in `skills` at `/skills/`. SvelteKit uses `BASE_PATH=/skills`. Keep the Archivist spaniel, iMac, lime accents and file-tree blueprint. Sync the released catalog through the existing build. Leave unpublished agent skills and generated data alone.
- Charts lives in `charts` at `/charts/`. Edit `directory/`, which `ci/directory.py` copies beside Helm's index. Preserve the seven-spoke HELM wheel, Captain Kube and nautical chart. Site changes must leave archive URLs and package bytes intact.
- The `johnbuhay` profile is Markdown with a linked banner. Keep its destinations current when routes change. Preserve the badge-free introduction, practical engineering principles and concrete project links. Never publish raw reference photos.

## Keep the experience continuous

Keep `navigation.css` and `navigation.js` byte-identical in `johnbuhay.github.io/public/`, `skills/static/` and `charts/directory/`. Compare the corresponding header markup in Astro’s layout, `skills/src/app.html` and `charts/directory/index.html` whenever the navigation changes.

Use the same three-stripe wordmark linking home, header geometry, focus treatment and breakpoint across all routes. Keep Home, About, Projects, Skills, Charts and Blog in that order. Highlight the current section in teal with aria-current, including Blog for articles. Keep repository links available in footers. Use normal links with working deep links, browser history and new-tab behavior. Resolve routes against the shared origin https://johnbuhay.github.io and test local builds mounted together.

Use one dark, light or system preference across the origin. Apply it before first paint, support blocked storage and respect reduced motion. Keep shared header assets equivalent across independent builds. Avoid dependencies on another site's running JavaScript. For a shared change, test transitions in both directions and back/forward navigation.

## Design and voice

- Audiowide for the lowercase wordmark and navigation, Montserrat for headings and body, JetBrains Mono for commands and metadata.
- Dark defaults are canvas #0D0D0F, surface #16161A, text #FAFAFA, teal #00F0D0, violet #9D4EDD and pink #FF2A85. Light mode uses white, #F4F4F6, #0D0D0F, #00A896, #7B2CBF and #E60067. Use CSS tokens, adequate contrast and a restrained lime #B4FF39 on dark Skills surfaces.
- Favor thin outlines, mechanical controls, subtle depth and low-contrast diagrams behind readable content. Keep personal illustrations in the classic cel-shaded style. Verify technical annotations against primary sources.
- Write in John's first-person voice. Explain developer experience, reliability and open-source work with verifiable examples. Keep technical commands copyable.

## Review and delivery

Build each changed site. Compare header positions at narrow, intermediate and desktop widths with long and short pages. Check keyboard navigation, theme persistence, active links, search, inspectors and download paths. Show a local preview for design review. Report which projects changed and what remains local. Commit, publish or deploy only within the user's instructions. Check workflow files before release. Portfolio and Charts deploy on main pushes, while Skills currently requires manual dispatch. Publishing agent skills is separate.
