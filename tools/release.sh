#!/usr/bin/env bash
# Release the thesis from the command line, without a CI runner: the same steps as
# .github/workflows/release.yml. Needs git, git-lfs, docker and an authenticated gh.
#
# Usage: tools/release.sh [--dry-run] [--remote NAME] vX.Y.Z
#   --dry-run      check and build only; nothing is tagged, pushed or published
#   --remote NAME  the git remote to release on (default: origin)
#
# Steps: check the tag against version.tex and CHANGELOG.md, create the annotated tag on
# HEAD if it does not exist yet, build thesis.pdf from the tagged commit in the pinned
# TeX Live container, push the tag, and create the release (or replace its PDF).
set -euo pipefail

image=${TEXLIVE_IMAGE:-texlive/texlive:TL2025-historic}
remote=origin dry=0 tag=
while [ $# -gt 0 ]; do
  case $1 in
    --dry-run) dry=1 ;;
    --remote) remote=${2:?--remote needs a name}; shift ;;
    -h|--help) sed -n '2,12p' "$0" | sed 's/^# \{0,1\}//'; exit 0 ;;
    *) tag=$1 ;;
  esac
  shift
done
[ -n "$tag" ] || { echo "usage: tools/release.sh [--dry-run] [--remote NAME] vX.Y.Z" >&2; exit 1; }
cd "$(git rev-parse --show-toplevel)"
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

say "Checking version.tex and CHANGELOG.md"
( cd "$work/src" && tools/release-notes.sh "$tag" ) > "$work/notes.md"

say "Building the PDF in $image"
docker run --rm -v "$work/src":/work -w /work -u "$(id -u):$(id -g)" -e HOME=/tmp "$image" tools/build.sh
asset="$work/thesis_${tag}.pdf"
cp "$work/src/thesis.pdf" "$asset"

if [ "$dry" = 1 ]; then
  mkdir -p build && cp "$asset" build/
  say "Dry run: built build/thesis_${tag}.pdf; nothing was tagged, pushed or published"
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
  say "Replacing the PDF of the existing release"
  gh release upload "$tag" "$asset" --clobber -R "$repo"
else
  say "Creating the release on $repo"
  gh release create "$tag" "$asset" --verify-tag --title "$tag" --notes-file "$work/notes.md" -R "$repo"
fi
gh release view "$tag" -R "$repo" --json url -q .url
