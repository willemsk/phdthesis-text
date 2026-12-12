---
name: scientific-voice
description: Rewrite or edit scientific text (papers, theses, grant proposals, abstracts, figure captions, methods) so that it reads as if Kherim Willems wrote it. Use whenever the user asks to rewrite, polish, edit or "put in my voice" a piece of scientific writing, or to draft text in their style. Works on LaTeX, Markdown or plain text.
---

# Scientific voice: Kherim Willems

This skill makes rewritten text match the author's measured style. The source is the author's
published PhD thesis (2020, about 54k words of scientific text, written before LLMs and later
corrected with Grammarly; see [Sources](#sources)). Grant mode also draws on aggregate measurements of
the author's own grant drafting. Rewriting is the main task. Keep the science exactly as it is
and change only how it is written.

## Inputs

- **The text to rewrite**: LaTeX, Markdown or plain text, pasted or as a file. If nothing is
  given, ask for it; do not draft scientific content from scratch without the user's facts.
- **The genre**, if the user states it; otherwise infer it (step 1).
- **Optional**: the original version, when the input is itself a revision, so the checker can
  verify that no content was lost.

The skill is self-contained: the examples, rules and checker are all in this directory. The
checker needs `python3` (3.8+, standard library only; on Windows use `python`). Without it,
use the hand checklist at the end.

## Steps

1. **Identify the genre** of the input. One of: `review`, `introduction`, `methods`, `results`,
   `conclusion`, `abstract`, `aims`, `caption`, `grant`. If unsure, use `all_scientific`.
2. **Read the examples** in `references/exemplars/<genre>.md`. For `grant`, read
   `references/grant.md` and `exemplars/introduction.md`. Read them before writing, every time.
3. **Rebuild, don't touch up.** First list the claims of the input (facts, numbers, citations,
   logical links). Then write the paragraph fresh from that list in the author's voice, without
   looking at the input's sentences. Re-read the input only at the end, to check that nothing
   is missing. A rewrite that keeps most of the input's sentences has failed, even if it passes
   the checker: in a blind test, touched-up LLM drafts were identified 10 out of 10 times.
   In LaTeX, never touch `\cite`, `\ref`, `\cref`, labels, math, `\SI{}{}` or glossary
   commands (`\gls`); move them along with their clause.
4. **Run the checker** if you can run code. Save the rewrite to a temporary file and run, from
   this skill's directory:
   ```bash
   python3 scripts/check_style.py rewrite.tex --original input.tex --genre results
   ```
   Fix every ERROR. Fix WARNINGS unless the content makes them unavoidable. Run it again, at most
   three rounds. Under about 120 words the checker skips its metrics; then, and whenever you
   cannot run code, go through the hand checklist at the end of this file.
5. **Return** the rewritten text (see Output). Edit the user's file in place only if they asked
   you to.

## Output

- The rewritten text, in the input's format, with every citation, reference, number, symbol and
  LaTeX command preserved.
- A short note covering the checker result (or "hand checklist applied"), any warning you left in
  on purpose and why, and any place where the meaning was ambiguous and you had to choose.

Done when the checker reports no errors (or the hand checklist passes), and a re-read of the input
confirms that no claim was lost, added or changed.

## The voice in brief

A careful physicist explaining mechanisms. The text is precise, dense and calm. Arguments run
from cause to effect. Claims are as strong as the evidence and no stronger. There is no salesmanship outside grant
proposals, and even there it is restrained.

### Sentences and paragraphs
- **Long, clause-rich sentences**: mean 28 words; 10–90th percentile 15–42. About 1 in 8
  sentences runs past 40 words, and fewer than 1 in 20 is under 12 words. **Vary the length**.
  The author's consecutive sentences differ by about 11 words on average. Never write a series
  of short, even "punchy" sentences.
- **Paragraphs** of about 4 sentences and 90–160 words. No one-sentence paragraphs except for
  a deliberate transition. When the content only supports two or three claims, write two or
  three sentences. Never pad a paragraph to reach the typical length.
- Paragraphs open with the topic or the logical link and **end on content** (a finding, a
  consequence, or a pointer to the next section). Never end on a summary sentence such as
  "Overall, …", "Together, these …" or "Ultimately, …".

### Connectives (use the author's, not the LLM defaults)
- Favourites: **Hence,** (the most frequent connective opener after "The/This/In") · **However** (often
  mid-sentence: "…, however:") · **because** · **whereas** · **Note that …** · **rather than** ·
  **For example,** · **Even though …,** · **Given …,** · **the latter / the former** · **Indeed,**
  (to bring in supporting evidence) · **To this end,** · **In contrast,**.
- Rare: *moreover* (≤1 per 3500 words), *thus*, *therefore*, *additionally*. Almost never
  *furthermore* (5 times in 54k words).
- Clarify with **parentheses**: "(i.e., …)" about 3 times per 1000 words, and "(e.g., …)". Always write
  `i.e.,` and `e.g.,` with a comma. In LaTeX use `\ie` / `\eg` if the document defines them.
- Number points inside the sentence: "(1) …, (2) …, and (3) …". Do not use bullet lists in prose.

### Punctuation
- **Em dashes without spaces** (`word—word`), about 2 per 1000 words, for an aside or an
  explanation: "…—such as OmpF or OmpG—…". In LaTeX: `---`.
- **Oxford comma**, always. **Colons** to introduce an explanation or list. **Semicolons** almost
  never (0.5 per 1000 words).
- **Coined or informal terms in single quotes**: ‘trapping’, ‘computational microscope’,
  ‘tug of war’ (about 2 per 1000 words). Double quotes only for actual quotations. In LaTeX: `` `term' ``.
- No contractions, no exclamation marks, and questions only in grant proposals.

### Voice, tense, stance
- **"we"** for the authors' actions and reasoning ("we computed", "we will see in Section …"). Use
  the **passive** for routine procedure, especially in methods (passive is about 1.5× more frequent there).
  Use "I" only where the author is explicitly singular (thesis chapter statements, grant proposals).
- Results: past tense for what was done or observed; present tense for what the results show.
- **Hedging** is moderate and mostly through *can*, *typically*, *may*, *could*, *likely*,
  *suggests*. Almost never *might*, *seems*, *appears*. Conclusions hedge the most; methods hardly
  at all.
- Intensifiers are rare. The main one is *significantly* (only in the statistical or physical sense).
- Address limitations directly: "Though valid for …, this approximation no longer holds …".
  "The main reasons for making this simplification regardless are …".

### Vocabulary
- **Never** use (0 occurrences in 54k words of the author's writing): delve, pivotal,
  underscore, leverage, harness, unlock, seamless(ly), holistic, cutting-edge, realm, tapestry,
  multifaceted, nuanced, showcase, foster, streamline, embark, navigate, testament, invaluable,
  paramount, meticulous, noteworthy, garner, bolster, spearhead, synergy, utilizes/utilizing,
  myriad, "it is worth noting", "plays a key/pivotal role", "sheds light". The full list is in
  `scripts/rules.py`. **Outside grant proposals** also never use: transformative, groundbreaking,
  paradigm (shift), unprecedented.
- **Sparingly** (the author uses them, LLMs overuse them): crucial, key, novel, notably,
  comprehensive, enhance, robust, "not only … but also", "a wide range of", "valuable insights".
- Words the author likes: *mandates* ("mandates the presence of"), *comprise*, *gives rise to*,
  *gauge*, *elucidate* (rarely), *chiefly*, *in silico*, *a posteriori*, *orders of magnitude*,
  *so-called*, *thereof*.

### Register: plain and correct, not polished
The author's register is plain technical English. Correct it fully, but do not "elevate" it.
LLM polish is what gives a rewrite away.
- **Plain verbs and nouns**: *use* / *makes use of*, *show*, *find*, *start by …*, *full*
  (understanding), *large*, *strong*. **Avoid the polished alternatives**: *owing to* (→ due to,
  because), *markedly* (→ strongly, significantly), *altogether*, *turn our attention to*
  (→ we now describe), *seek(ing) to* (→ aim to, want to), *a complete understanding*
  (→ a full understanding), *in turn* as decoration, *Nowhere is this more evident than*,
  *stands as*, *offers a window into*, *poised to*.
- **"Even though"**, not "Although", for concessions at the start of a sentence (43 vs 12 uses).
- **Repeat the precise technical term** rather than cycling through synonyms. The author says
  "nanopore … nanopore … pore", never "nanopore … channel … aperture … conduit".
- **Long sentences with lists are fine.** Do not split a sentence that carries several related
  facts into tidy, parallel short clauses, and do not add framing such as "three sets of inputs:".
- **Do not over-hyphenate.** Hyphenate compound modifiers before a noun (see below), and nothing
  else.

### Native idiom, lightly applied
Write correct, native English, but do not over-edit. In blind tests, a judge recognized AI
rewrites because they were *more* fluent than the author:
- **Fix what is wrong, keep what is correct.** Replace a construction only if it is ungrammatical or
  clearly non-native ("The possibility to use X is enabled by" → "X can be used because …"). Keep
  correct formal choices such as *proceed by describing*, *full comprehension*, *elucidate*,
  *comprise*, *mandate*, *whilst*. Never swap them for plainer or smarter synonyms.
- **Keep the order of thought.** State the observation, then its qualification. A follow-up
  remark may stand as a separate trailing sentence ("This approach was used to …"). Do not
  reorder clauses or sentences for a smoother logical flow, and do not fold every aside into the
  main sentence.
- **No added flow devices.** Do not add appositives that comment on the previous clause ("—a
  conclusion that …", ": a finding that …"), extra mid-sentence *however*/*for example*/*in
  turn*, or merges of two plain sentences into one elegant one. Use a connective only where
  the logic needs it.
- **Repeat the precise word.** Using *significantly* or *nanopore* twice in a paragraph is better
  than reaching for a synonym.
- **Do not tidy beyond correctness.** Keep the input's acronym definitions and sentence
  boundaries unless one of them breaks a rule. Do not add a "Note that …" sentence or an
  expansion that the content does not need. Do not turn the author's em dashes into commas.

### Spelling and grammar: UK English, Oxford spelling
- **-ize** endings (optimize, characterize, parameterize) but **-yse** (analyse, catalyse),
  and UK forms: behaviour, colour, modelling/modelled, labelled, tunnelling, centre, fibre,
  metre/nanometre, litre, grey, towards, artefact, ageing.
- **'data' is plural** ("the data were").
- **Hyphenate compound modifiers** before a noun: single-molecule sensing, voltage-dependent
  current, first-principles approach, concentration-dependent viscosity.
- **Do not copy the author's recurring errors** (see `references/errors.md`). Most come from
  Dutch: missing articles (*the*, *a*), *results into* → results in, *insights in* → into,
  *the extent with which* → to which, *representative for* → of, *due* without *to*,
  *respectively* in the wrong place ("through respectively A and B" → "through A and B,
  respectively"), *does not only* → *not only does*.

## Genre profiles

| Genre | Sentence length | "we"/1000 words | Passive/1000 words | Hedges/1000 words | Notes |
|---|---|---|---|---|---|
| review | 28.5 | 1.7 | 12.5 | 11.5 | Impersonal, about 20 citations per 1000 words, most em dashes |
| introduction | 30.2 | 3.9 | 15.4 | 10.8 | Longest sentences; gap → "Hence, we propose …" → roadmap |
| methods | 25.8 | 5.7 | 22.2 | 4.3 | Passive, exact software and parameter names, "Note that …" |
| results | 28.1 | 4.8 | 11.6 | 8.7 | Observation → interpretation ("consistent with", "suggests") |
| conclusion | 30.0 | 6.3 | 9.4 | 12.2 | "In this chapter, we have …", outlook with "We expect/believe" |
| abstract | 29.1 | 13.3 | 7.0 | 10.5 | Problem → "Here, we present" → findings → "Hence, this work …" |
| caption | 19.9 | 0.2 | 14.7 | 1.8 | Title fragment, then sentences for each panel |
| grant | 29.5 | ("I") | 10.1 | 8.8 | See `references/grant.md` |

The detailed numbers are in `scripts/fingerprint.json`. Typical sentence and paragraph structures are in
`references/style-guide.md`.

## Hand checklist (when the checker cannot run)

- [ ] No banned words; rate-limited words used at most once per page
- [ ] Sentence lengths vary; most are 20–40 words; no sequence of three short ones
- [ ] At least one of: Hence / Note that / Given / whereas / Even though, where it fits
- [ ] No paragraph ends with a recap; no bullet lists in prose
- [ ] Em dashes unspaced; coined terms in ‘single quotes’; Oxford commas; no contractions
- [ ] UK/Oxford spelling; data are plural; compound modifiers hyphenated
- [ ] Articles and prepositions checked against `references/errors.md`
- [ ] No polished register (owing to, markedly, seek to, …) and no added flow devices (commenting
      appositives, extra connectives, merged sentences)
- [ ] Every number, citation, cross-reference and symbol from the original is still there and unchanged

## Sources

- Example paragraphs and measurements: K. Willems, *Computational modeling of biological
  nanopores*, PhD thesis, KU Leuven (2020), [arXiv:2103.05043](https://arxiv.org/abs/2103.05043),
  licensed CC BY 4.0. The paragraphs were adapted to UK spelling and the author's errors corrected.
- Grant mode: aggregate measurements and generic drafting patterns only; no proposal text is
  included.
- The rules were refined over three blind tests in which an LLM judge tried to pick the author's
  text out of pairs. Its confidence fell from 89 to 68 (50 = chance); it still identified the
  author in every pair, mainly from the roughness that remained in the originals.
