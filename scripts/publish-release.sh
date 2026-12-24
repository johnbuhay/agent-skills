#!/usr/bin/env bash
# Publish the files in dist/ as a GitHub release and mark it latest.
# Safe to re-run: an existing release is reused and its files replaced.
#
# Usage: scripts/publish-release.sh
# Dry run unless PUBLISH=1. Needs gh, authenticated (GH_TOKEN in CI), and dist/
# built by build-discovery-index.mjs with this release's download URL.
#   RELEASE_TAG   default agent-skills-<commit>
set -euo pipefail

cd "$(dirname "$0")/.."
sha=${GITHUB_SHA:-$(git rev-parse HEAD)}
tag=${RELEASE_TAG:-agent-skills-$sha}

if [ ! -f dist/index.json ]; then
  echo "dist/index.json not found; run build-discovery-index.mjs first" >&2
  exit 1
fi
if [ "${PUBLISH:-}" != 1 ]; then
  echo "dry run: would publish release $tag at $sha with:"
  ls dist
  echo "set PUBLISH=1 to publish"
  exit 0
fi

gh release view "$tag" >/dev/null 2>&1 ||
  gh release create "$tag" --draft --target "$sha" \
    --title "Agent Skills $sha" \
    --notes "Automated Agent Skills discovery release for $sha."
gh release upload "$tag" dist/* --clobber
gh release edit "$tag" --draft=false --latest
