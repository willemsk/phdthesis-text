#!/usr/bin/env python3
"""Write the compact fingerprint shipped with the skill (numbers only, no text).

Usage: python3 export_skill_fingerprint.py thesis.jsonl [grant_draft.jsonl] out.json
"""

import json
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "skill/scientific-voice/scripts"))
from build_fingerprint import window_stats  # noqa: E402
from stylometry import measure  # noqa: E402

KEEP = ["we", "our", "i", "passive", "hedges", "intensifiers", "em_dash", "en_dash",
        "semicolon", "colon", "parenthesis", "quote_marks", "comma", "ie", "eg", "question"]
GENRES = ["review", "introduction", "methods", "results", "conclusion", "abstract",
          "aims", "appendix", "caption", "chapter_intro"]


def compact(paras):
    m = measure(paras)
    return {
        "words": m["words"],
        "sentence_length": m["sentence_length"],
        "paragraph": m["paragraph"],
        "per_1000_words": {k: m["per_1000_words"][k] for k in KEEP},
        "sentence_initial_connective_share": m["sentence_initial_connective_share"],
        "windows": window_stats(paras),
    }


def main():
    out = Path(sys.argv[-1])
    rows = [json.loads(l) for l in open(sys.argv[1])]
    fp = {"_note": "Author fingerprint. Thesis (2020, post-Grammarly), scientific prose; "
                   "'grant' from a grant draft by the author. "
                   "Rates are per 1000 words.",
          "all_scientific": compact([r["text"] for r in rows if r["genre"] not in ("preface", "caption")])}
    for g in GENRES:
        paras = [r["text"] for r in rows if r["genre"] == g]
        if paras:
            fp[g] = compact(paras)
    if len(sys.argv) == 4:
        fp["grant"] = compact([json.loads(l)["text"] for l in open(sys.argv[2])])
    out.write_text(json.dumps(fp, indent=1))
    print(f"{len(fp) - 1} genres -> {out}")


if __name__ == "__main__":
    main()
