#!/usr/bin/env bash
# Run Anthropic's quick_validate.py (from their skill-creator skill) on every
# skill in skills/ and plugins/*/skills/. Read-only. Downloads the validator at a pinned commit, so what runs
# changes only when VALIDATOR_REF does.
#
# Usage: scripts/quick-validate.sh
# Needs curl, and either uv or python3 with PyYAML.
set -euo pipefail

VALIDATOR_REF=1ed29a03dc852d30fa6ef2ca53a67dc2c2c2c563
url=https://raw.githubusercontent.com/anthropics/skills/$VALIDATOR_REF/skills/skill-creator/scripts/quick_validate.py

cd "$(dirname "$0")/.."
if command -v uv >/dev/null; then
  python=(uv run --quiet --no-project --with pyyaml==6.0.2 python)
elif python3 -c 'import yaml' 2>/dev/null; then
  python=(python3)
else
  echo "need uv, or python3 with PyYAML (python3 -m pip install pyyaml)" >&2
  exit 1
fi

work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
curl -fsSL -o "$work/quick_validate.py" "$url"

status=0
for skill in skills/*/ plugins/*/skills/*/; do
  printf '%s: ' "$skill"
  target=$skill
  # The validator rejects argument-hint, a Claude Code field that plugin skills
  # may set, so check a copy of SKILL.md without it.
  if [[ $skill == plugins/* ]]; then
    target=$work/skill/$(basename "$skill")
    mkdir -p "$target"
    sed '/^argument-hint:/d' "$skill/SKILL.md" >"$target/SKILL.md"
  fi
  "${python[@]}" "$work/quick_validate.py" "$target" || status=1
done
exit "$status"
