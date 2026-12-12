# Versioning

The thesis uses semantic versioning adapted to a document: `MAJOR.MINOR.PATCH`, tagged as `vMAJOR.MINOR.PATCH`.
The version lives in [`version.tex`](version.tex) (`\thesisversion`). It is printed on the copyright page and
added to the PDF keywords.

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
3. After merging to `main`, tag the merge commit and push the tag. The release workflow does the rest (see
   below). Then update the release link in the README.
4. Changes that do not touch the PDF (`README.md`, `writing-style/`, build scripts) do not bump the version.

Tags before `v1.5.0` used two parts (`v1.0` to `v1.4`). Read them as `vX.Y.0`.

## Releasing

```bash
git tag -a v1.5.0 -m v1.5.0 && git push imec v1.5.0
```

Pushing a `vX.Y.Z` tag starts [`.github/workflows/release.yml`](.github/workflows/release.yml), which:

1. stops if the tag does not match `\thesisversion` or if `CHANGELOG.md` has no `## vX.Y.Z` section;
2. builds the PDF with [`tools/build.sh`](tools/build.sh) in the pinned `texlive/texlive:TL2025-historic` image;
3. creates the GitHub release, with the changelog section as notes, and attaches `thesis_vX.Y.Z.pdf`.

To rebuild an existing release, run the workflow by hand (*Actions → Release → Run workflow*) with the tag. A
re-run replaces the PDF and keeps the release.

The job needs a runner that can run Docker containers. It asks for `ubuntu-latest` by default. If the host has
no such runner (on GitHub Enterprise Server), set the repository variable `RELEASE_RUNS_ON` to the runner
labels as JSON, for example `["self-hosted", "linux"]`.

To build the same PDF locally:

```bash
docker run --rm -v "$PWD":/work -w /work texlive/texlive:TL2025-historic tools/build.sh
```
