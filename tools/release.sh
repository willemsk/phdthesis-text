#!/usr/bin/env bash
# Release the thesis from the command line, without a CI runner: the same steps as
# .github/workflows/release.yml. Needs git, git-lfs, docker and an authenticated gh.
#
# Usage: tools/release.sh [--dry-run] [--remote NAME] vX.Y.Z
#   --dry-run      check and build only; nothing is tagged, pushed or published
#   --remote NAME  the git remote to release on (default: origin)
#
# Steps: check the tag against version.tex and CHANGELOG.md, create the annotated tag on
# HEAD if it does not exist yet, build the PDF from the tagged commit in the pinned
# TeX Live container, push the tag, and create or update the release.
#
# Old tags (v1.0 to v1.4, from before version.tex) can be rebuilt too: the script adds the
# version stamp to their sources with tools/stamp-version.sh, takes the release notes from
# the current CHANGELOG.md, and adds the PDF to the existing release. Their earlier
# attachments are kept.
#   for t in v1.0 v1.1 v1.2 v1.3 v1.4; do tools/release.sh --remote imec "$t"; done
set -euo pipefail

remote=origin dry=0 tag=
while [ $# -gt 0 ]; do
  case $1 in
    --dry-run) dry=1 ;;
    --remote) remote=${2:?--remote needs a name}; shift ;;
    -h|--help) sed -n '2,19p' "$0" | sed 's/^# \{0,1\}//'; exit 0 ;;
    *) tag=$1 ;;
  esac
  shift
done
[ -n "$tag" ] || { echo "usage: tools/release.sh [--dry-run] [--remote NAME] vX.Y.Z" >&2; exit 1; }
cd "$(git rev-parse --show-toplevel)"
top=$PWD
say() { printf '\033[1m==> %s\033[0m\n' "$*"; }

# The commit to release: the existing tag, or HEAD when the tag still has to be made.
if git rev-parse -q --verify "refs/tags/$tag" >/dev/null; then
  ref=$tag; new_tag=0
else
  if [ -n "$(git status --porcelain --untracked-files=no)" ]; then
    echo "error: uncommitted changes; commit them or tag the release commit yourself" >&2; exit 1
  fi
  ref=HEAD; new_tag=1
fi
commit=$(git rev-parse "$ref^{commit}")
say "Releasing $tag from $(git log -1 --format='%h %s' "$commit")"

# Work in a clean checkout of that commit, so local edits and build files cannot leak in.
work=$(mktemp -d)
trap 'git worktree remove --force "$work/src" >/dev/null 2>&1 || true; rm -rf "$work"' EXIT
git worktree add --quiet --detach "$work/src" "$commit"
( cd "$work/src" && git lfs pull >/dev/null )

image=texlive/texlive:TL2025-historic   # keep in step with .github/workflows/release.yml
legacy=0
git cat-file -e "$commit:version.tex" 2>/dev/null || legacy=1
say "Checking the tag and CHANGELOG.md"
if [ "$legacy" = 1 ]; then
  [ "$new_tag" = 0 ] || { echo "error: an old version needs its existing tag" >&2; exit 1; }
  ( cd "$work/src" && CHANGELOG="$top/CHANGELOG.md" "$top/tools/release-notes.sh" "$tag" ) > "$work/notes.md"
  say "Old tag: adding the version stamp and the current build script"
  "$top/tools/stamp-version.sh" "$work/src" "${tag#v}"
  # Build each old tag with the TeX Live of its time: v1.0 to v1.3 (2020-2021) use siunitx v2
  # options that TeX Live 2021 and later reject; v1.4 (2023) needs a newer biber than 2020 has.
  case $tag in
    v1.[0-3]) image=texlive/texlive:TL2020-historic ;;
  esac
  mkdir -p "$work/src/tools" && cp "$top/tools/build.sh" "$work/src/tools/"
else
  ( cd "$work/src" && tools/release-notes.sh "$tag" ) > "$work/notes.md"
fi

image=${TEXLIVE_IMAGE:-$image}
say "Building the PDF in $image"
docker run --rm -v "$work/src":/work -w /work -u "$(id -u):$(id -g)" -e HOME=/tmp "$image" tools/build.sh
asset="$work/phd-thesis-kherim-willems-${tag}.pdf"
cp "$work/src/thesis.pdf" "$asset"

if [ "$dry" = 1 ]; then
  mkdir -p build && cp "$asset" build/
  say "Dry run: built build/$(basename "$asset"); nothing was tagged, pushed or published"
  sed 's/^/    /' "$work/notes.md" | head -n 12
  exit 0
fi

# gh needs the host and repository of the remote, e.g. github.imec.be/owner/repo.
url=$(git remote get-url "$remote")
repo=$(sed -E 's#^(https?://|ssh://)?([^@/]+@)?##; s#:#/#; s#\.git$##' <<<"$url")

if [ "$new_tag" = 1 ]; then
  say "Tagging $commit as $tag"
  git tag -a "$tag" -m "$tag" "$commit"
fi
say "Pushing $tag to $remote"
git push "$remote" "refs/tags/$tag"

if gh release view "$tag" -R "$repo" >/dev/null 2>&1; then
  say "Updating the existing release: title, notes and PDF (other attachments are kept)"
  gh release edit "$tag" --title "$tag" --notes-file "$work/notes.md" -R "$repo" >/dev/null
  gh release upload "$tag" "$asset" --clobber -R "$repo"
else
  say "Creating the release on $repo"
  gh release create "$tag" "$asset" --verify-tag --title "$tag" --notes-file "$work/notes.md" -R "$repo"
fi
gh release view "$tag" -R "$repo" --json url -q .url
