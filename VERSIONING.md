# Versioning

The thesis uses semantic versioning adapted to a document: `MAJOR.MINOR.PATCH`, tagged as `vMAJOR.MINOR.PATCH`.
The version lives in [`version.tex`](version.tex) (`\thesisversion`). It is printed on the title page (under the
date), on the copyright page, and in the PDF keywords.

| Part | Bump when a change… | Examples |
|---|---|---|
| **MAJOR** | changes the scientific content: results, figures, data, conclusions, or the chapter structure | a new or rewritten chapter; a re-run simulation that changes a figure |
| **MINOR** | corrects what the text *states* without changing the findings | a wrong number, sign, unit, residue, panel or cross-reference; a missing mutant in a list |
| **PATCH** | changes only the wording or the presentation; every statement still means the same | grammar, spelling, typography, hyphenation, layout, cover images |

The defended text is `v1.0`, and the version stays at `1.x` as long as the findings are the ones that were defended.

Rules:

1. Bump `\thesisversion` in the same pull request as the change, using the highest part that the change needs.
   A pull request that contains both factual corrections and language fixes is a MINOR bump.
2. Add an entry to [`CHANGELOG.md`](CHANGELOG.md), with the date left as *unreleased* until the tag is made.
3. After merging to `main`, release with `tools/release.sh` or by pushing the tag (see below). Then update the
   release link in the README.
4. Changes that do not touch the PDF (`README.md`, `writing-style/`, build scripts) do not bump the version.

Tags before `v1.5.0` used two parts (`v1.0` to `v1.4`). Read them as `vX.Y.0`.

## Releasing

Both ways run the same checks and the same build: the tag must match `\thesisversion`, `CHANGELOG.md` must have a
`## vX.Y.Z` section (it becomes the release notes), and the PDF is built with [`tools/build.sh`](tools/build.sh)
in the pinned `texlive/texlive:TL2025-historic` image and attached as `phd-thesis-kherim-willems-vX.Y.Z.pdf`.

### From the command line (no runner needed)

Needs git, git-lfs, Docker and `gh` logged in to the host (`gh auth login --hostname github.imec.be`). On `main`,
after merging:

```bash
tools/release.sh --dry-run --remote imec v1.5.0   # check and build only: the PDF lands in build/
tools/release.sh --remote imec v1.5.0             # tag HEAD, push the tag, publish the release
```

The script builds from a clean checkout of the release commit, so uncommitted edits cannot end up in the PDF. It
creates the tag only after the build succeeds. If the tag already exists, the script releases that commit.
Running it again replaces the PDF and keeps the release.

### Rebuilding the old releases

The tags from before this scheme (`v1.0` to `v1.4`) can be rebuilt the same way, so that every release carries a
PDF from the same toolchain with the same name and a version stamp:

```bash
for t in v1.0 v1.1 v1.2 v1.3 v1.4; do tools/release.sh --remote imec "$t"; done
```

For such a tag the script builds the tagged sources with two additions:
- the version stamp, via [`tools/stamp-version.sh`](tools/stamp-version.sh), shown as "Version 1.4" and so on;
- the current `tools/build.sh`.

v1.0 to v1.3 are built with TeX Live 2020 (`TL2020-historic`), because they use siunitx v2 options that later
versions reject; v1.4 is built with TeX Live 2025 like new releases.

The text itself is that of the tag. The release notes come from the current `CHANGELOG.md`. The original
attachments of those releases (for example the print PDF with cover) are kept next to the rebuilt PDF. Old tags
are never moved or re-created.

If no runner will pick up the workflow, set the repository variable `RELEASE_IN_CI` to `false`, so that the tag
push does not also start a job that waits forever.

### In CI

Pushing a `vX.Y.Z` tag starts [`.github/workflows/release.yml`](.github/workflows/release.yml):

```bash
git tag -a v1.5.0 -m v1.5.0 && git push imec v1.5.0
```

To rebuild an existing release, run the workflow by hand (*Actions → Release → Run workflow*) with the tag.
The job needs a runner that can run Docker containers. It asks for `ubuntu-latest` by default. Set the
repository variable `RELEASE_RUNS_ON` to other runner labels as JSON, for example `["self-hosted", "linux"]`.

### Building without releasing

```bash
docker run --rm -v "$PWD":/work -w /work texlive/texlive:TL2025-historic tools/build.sh
```
