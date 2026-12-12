# Blind test 2 (2026-12-12)

What changed since test 1:
- The skill now has "Rebuild, don't touch up" (rewrite from a list of claims) and a Register
  section that bans the polished words (*owing to*, *markedly*, *seek to*, …).
- **The originals were copy-edited** by a separate agent: grammar, agreement, artefacts. The
  author chose full correction, so the comparison is now against what the author's text looks like
  after correction. One content change made by the copy-editor (α-tongue → β-tongue) was reverted.
- **One condition per judge**, so each original is seen only once: judge A sees edited originals vs
  skill rewrites, judge B sees edited originals vs LLM drafts (the baseline).

Same 10 held-out paragraphs, same LLM drafts as in test 1.

## Result

| | Judge correct | Mean confidence | Rewrite vs draft similarity |
|---|---|---|---|
| Test 1: skill rewrite (touch-up) | 10/10 | 89 | 0.93 |
| Test 2, judge B: LLM draft (baseline) | 10/10 | 81.5 | — |
| Test 2, judge A: skill rewrite (rebuild) | **10/10** | **75.5** | 0.73 |

The rewriter now really rewrites, and the judge is less certain (one pair at 60). It still
identifies every original. With n = 10, 10/10 is far from chance (p ≈ 0.001).

## What still gives the AI away (judge A's cues)

The remaining signal is no longer errors. It is **phrasing that is grammatical but not native**, plus
the **order of thought**:

1. **Nominal phrasing, sounding slightly non-native, that survives copy-editing**: "The use of X is made
   possible by", "we now proceed by describing", "observational time window", "full comprehension",
   "amount of force", "whilst", "elucidate the propensity". None of these is an error.
2. **Sentences follow the order of thought.** The author adds a qualification as a sentence at the end
   ("This approach was used to …"); the AI moves it to where it fits logically.
3. **No added flow devices.** The AI introduces appositives after an em dash or colon ("—a
   conclusion that …"), moves *however* and *for example* into the middle of a sentence, and merges sentences
   into one smooth sentence.
4. **Repetition of the precise word** ("significantly … significantly").
5. **Plainness the other way round:** the AI chose plainer, more exact words ("gauge how readily", "helps to explain")
   where the author used a slightly formal Latinate word.

## Interpretation

With full correction, the author's text is still recognizable by **correct but Continental
phrasing** (nominal constructions, Latinate verbs, *whilst*, *proceed by*, thought-order). The
skill currently tells the rewriter to write idiomatic, native-sounding English. That alone is enough
to give it away.

The next lever does not reintroduce errors: tell the rewriter to choose the author's
grammatical-but-Continental options deliberately, and to keep the order of thought. Whether this
fits the author's intent behind "full correction" is the author's decision.

Caveats: the judge is itself an LLM with a strong prior that "AI = smooth". Ten pairs is a small
sample. A human colleague would be a better final judge.
