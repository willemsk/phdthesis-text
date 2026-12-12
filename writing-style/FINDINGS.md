# Phase 1 findings: style fingerprint

Corpus: the thesis after the Grammarly pass (HEAD), so your accepted corrections are included.
That gives 534 paragraphs and about 62k words of clean text. Without preface and figure captions,
about 54k words of scientific text remain. The tooling is in `build/`; the numbers are in
`corpus/fingerprint_thesis.json`.

Regenerate with:

```bash
python3 build/extract_corpus.py HEAD corpus/thesis_2023.jsonl --repo ..
python3 build/build_fingerprint.py corpus/thesis_2023.jsonl corpus/fingerprint_thesis.json
```

## 1. Your measured habits (scientific text, all genres)

| Feature | Value | What it means for the skill |
|---|---|---|
| Sentence length | mean 27.8 words, SD 11.1, 10–90th percentile 15–42 | Long, information-dense sentences, but with a wide spread |
| Variation | consecutive sentences differ by 11.5 words on average | The rhythm is uneven. Models write sentences of very even length |
| Short sentences (<12 words) | 4.6 % | Rare. A model's short "punch" sentences don't sound like you |
| Very long sentences (>40 words) | 12 % | About one sentence in eight is very long |
| Paragraph | 4.2 sentences, about 115 words | Medium length; one-sentence paragraphs are rare |
| Commas | 63 per 1000 words | Lots of subordinate clauses |
| Parentheses | 25 per 1000 words | Very frequent: asides, symbols, (i.e., …), (e.g., …), figure references |
| Em dash | 2.2 per 1000 words, unspaced (`word—word`) | You use them, sparingly |
| Semicolon | 0.5 per 1000 words | Almost never |
| Oxford comma | 96 with vs 13 without | Yes, consistently |
| Spelling | American (-ize 202:3, behavior, modeling, center) | Except "towards" (25 vs 19 "toward") |
| Contractions | 0 | None |
| "we" | 5 per 1000 words; "I" almost only in the preface | |
| Passive voice | 14.6 per 1000 words (methods 22, appendix 27) | Passive in methods, active "we" in results |
| i.e., / e.g., | 2.9 / 1.0 per 1000 words | Always written "i.e.," with a comma, often inside parentheses |

**How your sentences start:** "The", "This", "In", "For", "To", **"Hence"** (51 times!), "With", "As",
"We", "However", "Even", **"Note"** (that), "Because", "Where", "These", "Finally",
"Nevertheless", "Additionally", "Given", "Next".

**Favorite connectives (per 1000 words):** *hence* 1.5 · *however* 1.1 · *because* 0.9 · *whereas* 0.7 ·
*note that* 0.6 · *rather* 0.6 · *for example* 0.5 · *first/finally* 0.5 · *nevertheless* 0.4.
Note what is rare: *moreover* 0.3, *thus* 0.2, *therefore* 0.2, and *furthermore* appears only 5 times
in 54k words. Models overuse exactly these, and you prefer *hence* and *note that*.

**Hedging:** mostly through *can* (4.7) and *typically, may, could, likely, often*. Almost never
*might*, *seems*, *appears*. The most frequent intensifier is *significantly*.

## 2. Differences between genres

| Genre | Words | Sentence length | "we" | Passive | Hedges | Citations | Notes |
|---|---|---|---|---|---|---|---|
| review (ch. 1) | 15k | 28.5 | 1.7 | 12.5 | 11.5 | 20.4 | Impersonal, heavy on citations, most em dashes |
| introduction | 3.6k | 30.2 | 3.9 | 15.4 | 10.8 | 29.8 | Longest sentences, most citations |
| methods | 6.5k | 25.8 | 5.7 | **22.2** | 4.3 | 15.0 | Passive, factual, barely hedged |
| results | 14.5k | 28.1 | 4.8 | 11.6 | 8.7 | 5.7 | Most semicolons |
| conclusion | 5.7k | 30.0 | 6.3 | 9.4 | **12.2** | 9.1 | Active voice, most hedging, most connectives at sentence start |
| abstract | 1.4k | 29.1 | **13.3** | 7.0 | 10.5 | 0 | Densest use of "we" |
| captions | 6.6k | 19.9 | 0.2 | 14.7 | 1.8 | 10.6 | Separate style: short, unhedged |

## 3. Mistakes to correct, not copy (from the Grammarly diff, 438 edits)

Full list: `corpus/grammarly_edits.md`.

1. **Missing articles:** *the* (35×), *a* (10×). For example "at either side of ⟦the⟧ pore",
   "build up ⟦a⟧ sufficient force".
2. **Missing or wrong prepositions** (probably influenced by Dutch):
   *drift due ⟦to⟧*, *some ⟦of⟧ the most*, *results into → results in*, *insights in → into*,
   *representative for → of*, *the extent with which → to which*, *a change of → in*,
   *lends itself well for → to*, *by means of → using*.
3. **Compound modifiers without hyphens:** *concentration dependent*, *single molecule*,
   *first principles*, *well equilibrated* (used as adjectives).
4. **Agreement and typos:** *where → were* (4×), *data was → were*, *provides → provide*.
5. **Commas:** 77 commas added after introductory phrases, 27 removed. This is mostly Grammarly's preference.

## 4. Grant text

A grant draft by the author was also measured. It is close to the thesis on every measure, and its
numbers are used for the skill's grant mode. The grant itself is unpublished, so its text and
detailed statistics are kept out of this repository.

## 5. Open points

- "towards" vs "toward": your 2021 text consistently had "towards", and Grammarly partly changed it.
  Which do you want?
- Next step: select example passages for each genre and draft `SKILL.md` and `check_style.py`.
