# writing-style

A portable skill that rewrites scientific text in the thesis author's voice, plus the pipeline
that measured that voice.

```
skill/scientific-voice/          <- the skill (copy this folder anywhere)
  SKILL.md                       rules, workflow, genre profiles, hand checklist
  references/exemplars/*.md      23 real paragraphs across 8 genres, UK spelling, errors corrected
  references/style-guide.md      sentence-level constructions with examples
  references/errors.md           recurring errors to correct (from the Grammarly diff)
  references/grant.md            grant-proposal mode
  scripts/check_style.py         checker: style metrics, banned words, errors, UK spelling,
                                 content preservation (--original)
  scripts/fingerprint.json       per-genre numbers (no text)
build/                           corpus pipeline (needs this repo's git history)
corpus/                          extracted thesis text, fingerprints, Grammarly edits
FINDINGS.md                      phase-1 analysis
```

## Using the checker

```bash
python3 skill/scientific-voice/scripts/check_style.py draft.tex --original orig.tex --genre results
```

Genres: review, introduction, methods, results, conclusion, abstract, aims, appendix, caption,
grant, all_scientific. Exit code 1 when there are errors.

## Rebuilding from the sources

```bash
python3 build/extract_corpus.py HEAD corpus/thesis_2023.jsonl --repo ..
python3 build/extract_corpus.py 3f00729 corpus/thesis_2021.jsonl --repo ..
python3 build/mine_corrections.py corpus/thesis_2021.jsonl corpus/thesis_2023.jsonl corpus/grammarly_edits.md
python3 build/build_fingerprint.py corpus/thesis_2023.jsonl corpus/fingerprint_thesis.json
python3 build/extract_grant.py <grant-repo> <rev> corpus/grant_draft.jsonl <file.tex>
python3 build/export_skill_fingerprint.py corpus/thesis_2023.jsonl corpus/grant_draft.jsonl skill/scientific-voice/scripts/fingerprint.json
python3 build/make_exemplars.py corpus/thesis_2023.jsonl skill/scientific-voice/references/exemplars
```

The grant corpus (`corpus/grant_*`) is git-ignored: the grant is unpublished and this
repository is public. Only aggregate numbers from it reach the skill.
