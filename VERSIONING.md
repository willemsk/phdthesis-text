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
3. After merging to `main`, tag the merge commit (`git tag -a vX.Y.Z`), push the tag, and publish a GitHub
   release with the PDF. Then update the release link in the README.
4. Changes that do not touch the PDF (`README.md`, `writing-style/`, build scripts) do not bump the version.

Tags before `v1.5.0` used two parts (`v1.0` to `v1.4`). Read them as `vX.Y.0`.
