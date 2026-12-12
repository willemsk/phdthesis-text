# Style guide: sentence-level patterns

The numbers come from 54k words of the author's scientific prose. The patterns are quoted, with
UK spelling, from the thesis. Use this file when the examples alone do not settle a choice.

## How sentences start (share of all sentences)

The (18%) · This (7%) · In (6%) · For (4%) · To (3%) · **Hence** (2.6%) · With · As · We ·
However · **Even** (though/if/at) · **Note** (that) · Because · Where · These · Finally ·
Nevertheless · Additionally · **Given** · Next.

About one in five sentences opens with a connective. "This" is usually followed by a noun
("This approach …", "This behaviour …") or by a verb that refers back precisely
("This means that …", "This allowed us to …").

## Recurring constructions

| Construction | Example from the thesis |
|---|---|
| Gap, then proposal | "To the best of our knowledge, no attempt has been made to … Hence, we propose …" |
| Cleft for emphasis | "It is here that modelling approaches—be it analytical or computational—can …" |
| Premise opener | "Given the relatively high motility of proteins, the creation of … mandates …" |
| Concession | "Even though this will significantly increase the computational cost, it would still be …" |
| Contrast within a sentence | "whereas BNPs are formed through bottom-up self-assembly …, SSNPs are fabricated …" |
| Late *however* | "This division runs deeper than just the material, however: …" |
| Two-sided framing | "… on the one hand, and by altering the ionic strength … on the other." |
| Inline enumeration | "(1) a fully protonated PQR molecule …, (2) the per-residue values …, (3) …, and (4) …" |
| Clarifying parenthesis | "the equilibrium (i.e., without an external bias voltage) electrostatic interactions" |
| Pointer forward | "… will be discussed in more detail in [REF]." / "In the next sections we will describe …" |
| Honest limitation | "Though valid for electroneutral bulk solutions, this approximation no longer holds inside …" |
| Justification after the fact | "… justifying our choice a posteriori." |
| Reader guidance | "Note that when an external electric field is applied, … must be taken into account." |
| Consequence | "This effectively deepens the energy minimum, which should manifest as an increase of …" |
| Evidence marker | "Indeed, an intact N-latch was found to be essential for …" |
| Hedged inference | "This behaviour is consistent with … and it suggests that …" |

## Reporting results

- Order: what was measured, then what it shows, then how it fits earlier work.
  "Subsequent characterization of their dwell times revealed that … We observed a similar increase
  for … This behaviour is consistent with … [CIT] and it suggests that …".
- Give magnitudes in the text ("rises 1.7-fold", "by several orders of magnitude", "up to six
  orders of magnitude") rather than adjectives such as "dramatic" or "remarkable".
- Name the physical mechanism behind every trend. The author explains *why*, in terms of forces,
  energies, charges and flows.

## Citing the literature

- One clause per finding, with the citation directly after the claim it supports, often in
  the middle of a sentence: "…the dwell time of His-tagged proteins could be prolonged up to six
  orders of magnitude [CIT]."
- Credit groups by name when it matters: "Luchian and co-workers showed …", "Lukoyanova et al.
  [CIT] revealed that …".
- After several prior approaches, close the survey with the limitation that motivates the work:
  "Although promising, none of these approaches could …".

## Tone

- Confident but never promotional. Strong words are earned by data: "excellent agreement" appears
  only next to a quantitative comparison.
- Occasional light, concrete imagery in single quotes: ‘tug of war’, ‘computational microscope’,
  ‘stickiness’. Use about one per page, never as decoration.
- Personal voice ("I") only in the thesis chapter statements and the preface. The preface is a
  different register (short sentences of about 17 words, warm, informal) and is not a model for
  scientific text.

## LaTeX conventions in the author's sources

- `\gls{}`/`\glspl{}`/`\glsfirst{}` for acronyms; `\SI{value}{unit}`, `\SIrange{}{}{}`; `\cref{}`;
  `\cite{}` placed before the full stop; `~` before `\cite` and `\cref`; `\ie`/`\eg`/`\etal`
  macros; `---` for em dashes with no spaces; `` `single quotes' `` for coined terms.
- Keep all of these as they are when rewriting.
