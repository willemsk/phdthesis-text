#!/usr/bin/env python3
"""Write references/exemplars/<genre>.md from hand-picked thesis paragraphs.

Spelling is converted to UK/Oxford and the author's known errors are corrected,
so the skill never imitates a mistake. Annotations are hand-written below.

Usage: python3 make_exemplars.py corpus/thesis_2023.jsonl skill/scientific-voice/references/exemplars
"""

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "skill/scientific-voice/scripts"))
import rules as R  # noqa: E402

PICKS = {
    "review": [
        (36, "Compares two structures, reports what changes and what stays the same, ends on a plain factual sentence. Note '(i.e., the ‘N-latch’)', the numbered '(1) … and (2) …' inside a sentence, and the 'Indeed,' that brings in supporting evidence."),
        (93, "Em dash to explain a term ('enthalpic in nature—they originate …'). The last sentence tells the reader what the text will and will not cover, and where the rest is discussed."),
        (28, "Classification paragraph. 'This division runs deeper than just the material, however:' puts 'however' late in the sentence and uses a colon for the explanation. The paragraph ends by pointing ahead ('In the next sections we will …')."),
        (110, "Technical review: explains a term in a parenthesis '(NVT: number, volume, and temperature)', then 'In contrast,' and an example sentence that lists citations."),
    ],
    "introduction": [
        (303, "Gap and proposal: 'To the best of our knowledge, no attempt has been made … Hence, we propose …'. Lists in long sentences and an em-dash aside, and ends with a roadmap ('In [REF] we detail …')."),
        (231, "Short literature survey: one sentence per prior approach, each with its own citation, then 'Although promising, none of these approaches could …' to name the gap."),
        (232, "Mechanistic context: 'Given the relatively high motility of proteins, … mandates …'. Prior work is credited by name ('Luchian and co-workers')."),
    ],
    "methods": [
        (325, "States an approximation, says where it breaks down, why it is used anyway, and that it is justified 'a posteriori'. Frank about limitations."),
        (148, "Short reasoning about a modelling choice: 'Given that …, we do not expect … Therefore, we opted not to …'."),
        (167, "Describes software: what was extended, the inputs listed as (1)–(4) inside one sentence, and where it was applied."),
        (285, "Data analysis: passive for routine steps, active 'we' for the author's choices, exact software and algorithm names, and a 'Note that …' sentence explaining a technical trick."),
    ],
    "results": [
        (237, "Motivates the next analysis: em-dash aside, '(i.e., …)' to clarify, 'whereas', and 'Hence, we will start by …'."),
        (250, "Observation, then interpretation: 'revealed that', 'We observed a similar …', 'This behaviour is consistent with …', 'it suggests that'. Hedged, and refers back to previous work."),
        (172, "Explains a mechanism in physical terms: 'Hence, these pores are expected to …', 'Indeed, …', an informal image in single quotes (‘tug of war’) and a careful 'may cause'."),
    ],
    "conclusion": [
        (331, "Chapter summary: 'In this chapter, we have developed …', then 'These include …' with several '(i.e., …)' clarifications."),
        (396, "Outlook: 'We expect …', 'We believe … can aid with (1) …, (2) …, and (3) …', 'For example, …', with 'could' and 'may' as hedges."),
    ],
    "abstract": [
        (296, "Paper abstract: problem ('Despite …, … is currently unavailable'), consequence, 'Here, we present …', what makes it work, what it yields, and 'Hence, this work provides …'."),
        (0, "Thesis abstract opening: starts from a broad picture, then narrows to the topic with an em-dash and colon construction ('a tiny, yet highly versatile sensor: the biological nanopore')."),
    ],
    "aims": [
        (9, "Objectives paragraph: 'Hence, it is not surprising that …', then each chapter's goal in the present tense with 'we use', 'we map out', 'will be used'."),
        (8, "Explains the choice of method: names the obvious tool, its cost ('comes at a heavy computational cost: …'), and why the work uses something else ('rather than')."),
    ],
    "caption": [
        (136, "Caption: a title fragment first, then complete sentences explaining the panels (left/middle/right)."),
        (134, "Caption: (A)/(B) panel references written as [REF], a mechanistic explanation, and an em dash at the end."),
        (337, "Data caption: what is plotted, against what, and what the markers and shading mean."),
    ],
}

# Corrections beyond spelling (the author's own errors that survived Grammarly)
FIXES = {
    110: [("keep constant the total energy or the temperature of the system, the time-average of the MD trajectory will correspond to respectively the canonical (NVT: number, volume, and temperature), or microcanonical (NVE: number, volume, and energy) ensemble.",
           "keep the total energy or the temperature of the system constant, the time-average of the MD trajectory will correspond to the microcanonical (NVE: number, volume, and energy) or the canonical (NVT: number, volume, and temperature) ensemble, respectively.")],
    172: [("`tug of war'", "‘tug of war’"), ("caused by force", "caused by the force")],
    134: [("the electric field generated by these forces are", "the electric fields generated by these interactions are")],
    0: [("near atomistic precision", "near-atomistic precision"), ("“translocates”", "‘translocates’")],
    8: [("the primary computational tool for studying biological nanopores are", "the primary computational tools for studying biological nanopores are")],
    137: [("through respectively FraC and ClyA nanopores", "through FraC and ClyA nanopores, respectively")],
    9: [("within the several variants", "within several variants"), ("the electrostatics energy", "the electrostatic energy")],
    231: [("a lipid bilayer coated nanopore", "a lipid-bilayer-coated nanopore")],
}

HEADER = """# Exemplars: {genre}

Real paragraphs by the author (K. Willems, PhD thesis, KU Leuven, 2020, arXiv:2103.05043, CC BY 4.0). Spelling is converted to UK/Oxford and the
author's known errors are corrected. Placeholders: [CIT] = citation, [REF] = reference to a figure, section or
equation, [QTY] = quantity with unit, [MATH] = inline symbol, [EQ] = display equation.

Imitate how the paragraphs are built, their rhythm and connectives, not their content.
"""


def to_uk(t):
    for us, uk in R.UK_SPELLING.items():
        if us in R.SPELLING_CHECK_ONLY:
            continue
        t = re.sub(r"\b" + us + r"(?=(s|es|ed|ing)?\b)", lambda m: (uk[0].upper() + uk[1:]) if m.group(0)[0].isupper() else uk, t, flags=re.I)
    return t.replace("towardss", "towards").replace("α HL", "αHL").replace("β -", "β-")


def main():
    rows = [json.loads(l) for l in open(sys.argv[1])]
    out = Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    for genre, picks in PICKS.items():
        parts = [HEADER.format(genre=genre)]
        for i, (idx, note) in enumerate(picks, 1):
            t = rows[idx]["text"]
            for a, b in FIXES.get(idx, []):
                assert a in t, (idx, a)
                t = t.replace(a, b)
            t = to_uk(t)
            parts.append(f"## {genre.capitalize()} {i}\n\n> {t}\n\n**Why it is typical:** {note}\n")
        (out / f"{genre}.md").write_text("\n".join(parts))
        print(f"{genre}: {len(picks)} -> {out / (genre + '.md')}")


if __name__ == "__main__":
    main()
