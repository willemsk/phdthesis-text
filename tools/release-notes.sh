#!/usr/bin/env bash
# Check that a tag matches \thesisversion and print its CHANGELOG.md section (without the heading).
# Usage: tools/release-notes.sh vX.Y.Z > notes.md      (run from the repository root)
# Used by tools/release.sh and .github/workflows/release.yml.
set -euo pipefail
tag=${1:?usage: tools/release-notes.sh vX.Y.Z}

if ! [[ $tag =~ ^v[0-9]+\.[0-9]+\.[0-9]+$ ]]; then
  echo "error: '$tag' is not a vX.Y.Z tag" >&2; exit 1
fi
version=$(sed -n 's/.*\\newcommand{\\thesisversion}{\([^}]*\)}.*/\1/p' version.tex)
if [ "v$version" != "$tag" ]; then
  echo "error: \\thesisversion in version.tex is '$version', but the tag is '$tag'" >&2; exit 1
fi
notes=$(awk -v h="## $tag" '
  index($0, h) == 1 && (length($0) == length(h) || substr($0, length(h) + 1, 1) == " ") {on = 1; next}
  on && /^## / {exit}
  on {print}' CHANGELOG.md)
if ! grep -q '[^[:space:]]' <<<"$notes"; then
  echo "error: CHANGELOG.md has no '## $tag' section" >&2; exit 1
fi
printf '%s\n' "$notes"
