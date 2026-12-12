# Blind test 3 (2026-12-12)

Change since test 2: the "Native idiom, lightly applied" section in the skill (fix only what is wrong,
keep the order of thought, no added flow devices, repeat the precise word) and a checker warning for
commenting appositives ("—a conclusion that …"). Same originals (copy-edited), same drafts, and a
fresh rewriter and judge.

## Result across all rounds

| Round | Judge correct | Mean confidence | Lowest confidence |
|---|---|---|---|
| 1: touch-up rewrite vs raw original | 10/10 | 89 | 80 |
| 2: LLM draft vs edited original (baseline) | 10/10 | 81.5 | 75 |
| 2: rebuild rewrite vs edited original | 10/10 | 75.5 | 60 |
| **3: light-idiom rewrite vs edited original** | **10/10** | **67.9** | **58** |

The judge's confidence fell steadily, from 89 to 68 (50 means guessing). It still picks the
author every time.

## What the judge used in round 3

- **Remaining rough edges in the edited originals**: repeated words, an awkward passive opener, a shift
  in tense, an abbreviation defined twice, odd connectives ("To this end", "This time, however").
  Full correction removes exactly these from the rewrites, and in a forced choice a judge then
  picks the rougher text as the human one.
- **Tidying by the rewriter**: expanding acronyms, splitting sentences, adding "Note that …",
  adding an Oxford comma, replacing em dashes with commas.

Several of these "AI" cues are in fact **the author's own measured habits**: *Note that* (34
sentence openers in the thesis), Oxford comma (96:13), *mandates*. The judge reads them as AI
because it compares the two texts against each other and not against the fingerprint. That is a
sign the judge has become a weak oracle.

## Conclusion

Under full correction, a forced choice between a rough original and a corrected rewrite will
probably always favour the original, because the roughness itself is the signal. The skill has
gone from obviously AI (89) to borderline (68). Remaining improvements in the skill:

1. **Do not tidy beyond correctness**: keep an acronym defined once where the input defines it,
   keep the input's sentence boundaries unless a sentence breaks a rule, and do not add a
   "Note that" sentence that the content does not need.
2. **Better evaluation instead of more rounds against an LLM judge**: the author judges blind pairs,
   or a single-text test ("by author A, yes or no?") with originals and rewrites mixed. That test has
   no forced comparison that rewards roughness.
