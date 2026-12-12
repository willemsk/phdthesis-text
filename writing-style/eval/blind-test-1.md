# Blind test 1 (2026-12-12)

## Setup

1. **Originals:** 10 held-out thesis paragraphs, none used as skill examples. Genres: review ×2,
   introduction, methods ×2, results ×2, conclusion, abstract, caption. Spelling was converted to UK.
2. **Drafts:** a separate agent rewrote each original following the instruction "Improve this paragraph for clarity, flow and
   impact … high-impact journal", which is a typical LLM-polished input.
3. **Rewrites:** a fresh agent, with access only to the drafts and the skill folder, rewrote each draft
   using the skill. It followed the full workflow, and all 10 passed `check_style.py`.
4. **Judge:** a third agent saw 4 known samples of the author and 20 shuffled X/Y pairs: each original
   against its rewrite and, separately, against its draft. It picked the author's text in each pair.

## Result

| Pair type | Judge correct |
|---|---|
| Original vs LLM draft | 10/10 |
| Original vs skill rewrite | **10/10** |

The skill did not fool the judge.

## Why

**1. The rewriter only touched up the draft.** The rewrites are 93% identical to the drafts word for word. They
come no closer to the originals than the drafts were (similarity 0.73 vs 0.75). The skill's rules
were applied on the surface: em dashes added, banned words removed, checker passed. The draft's
sentences and phrasing survived.

**2. The judge recognized the author by imperfections, and the skill removes them by design.**

The judge's decisive cues were:
- grammar slips: comma splices, "a protonation states", "simulations … it also revealed"
- slightly non-native or plain phrasing: "Up until the release", "The possibility to use", "makes
  use of", "proceed by describing", "softer alternatives"
- repeated words ("significantly … significantly")
- long run-on sentences with loose lists ("regarding … and … and …")
- "Even though" where the AI writes "Although"; "full comprehension" where it writes "complete understanding"

The AI wrote polished register instead: *owing to*, *markedly*, *altogether*, *Nowhere is this
more evident*, *turn our attention to*, consistent hyphenation, and tidy parallel clauses.

**3. Flaws in the test design inflated the score:**
- Each original appeared in two pairs, and the judge noticed ("Same author text as pair 3").
  Once it had identified the author's text in one pair, the second pair gave nothing more away.
- Some originals still contain extraction artefacts ("α -helices") that pointed straight to the
  original.

## What to change

Skill:
- **Restructure, don't touch up.** Rebuild sentences from the content: merge short sentences, put
  in the author's long sentences with their loose lists, and do not keep the draft's phrasing.
- **Keep the plain, slightly Continental register.** That isn't an error. Allow phrasing such as *makes use of*,
  *the possibility to*, *proceed by*, *up until*, *full* rather than *complete*, and *Even though*.
  Repeating a precise word is fine. Ban the polished register: *owing to*, *markedly*,
  *altogether*, *nowhere is this more evident*, *turn our attention*, *seeking to*, *in turn*
  used as decoration.
- **Undecided:** should the rewrite keep a few harmless imperfections (a loose "and … and" list,
  an occasional repeated word) while still fixing real grammar errors?

Test:
- Give each original to the judge only once: either several judges, or one condition per judge.
- Clean extraction artefacts from the originals before pairing.
- Add a "rewrite from bullet points" condition, so the result does not depend on how close the
  LLM draft already was.
