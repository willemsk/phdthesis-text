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
in the pinned `texlive/texlive:TL2025-historic` image and attached as `thesis_vX.Y.Z.pdf`.

### From the command line (no runner needed)

Needs git, git-lfs, Docker and `gh` logged in to the host (`gh auth login --hostname github.imec.be`). On `main`,
after merging:

```bash
tools/release.sh --dry-run --remote imec v1.5.0   # check and build only: build/thesis_v1.5.0.pdf
tools/release.sh --remote imec v1.5.0             # tag HEAD, push the tag, publish the release
```

The script builds from a clean checkout of the release commit, so uncommitted edits cannot end up in the PDF. It
creates the tag only after the build succeeds. If the tag already exists, the script releases that commit.
Running it again replaces the PDF and keeps the release.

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
