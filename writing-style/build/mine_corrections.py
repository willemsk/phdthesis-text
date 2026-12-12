#!/usr/bin/env python3
"""Word-level diff between two aligned corpus versions (e.g. pre/post Grammarly).

Usage: python3 mine_corrections.py before.jsonl after.jsonl out.md

Groups every edit as (removed -> inserted) with a few words of context and
counts how often the same normalised edit recurs, so systematic habits stand
out from one-off typos.
"""

import collections
import difflib
import json
import re
import sys


def load(p):
    return [json.loads(l) for l in open(p)]


def tok(s):
    return re.findall(r"\[\w+\]|[\w’'-]+|[^\w\s]", s)


def main():
    a, b, out = load(sys.argv[1]), load(sys.argv[2]), sys.argv[3]
    assert len(a) == len(b), "corpora are not aligned"
    edits = collections.defaultdict(list)
    for ra, rb in zip(a, b):
        if ra["text"] == rb["text"]:
            continue
        ta, tb = tok(ra["text"]), tok(rb["text"])
        sm = difflib.SequenceMatcher(None, ta, tb, autojunk=False)
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            if op == "equal":
                continue
            old, new = " ".join(ta[i1:i2]), " ".join(tb[j1:j2])
            ctx = " ".join(ta[max(0, i1 - 5):i1]) + " ⟦" + old + " → " + new + "⟧ " + " ".join(ta[i2:i2 + 5])
            edits[(old.lower(), new.lower())].append((ra["chapter"], ctx))
    total = sum(len(v) for v in edits.values())
    with open(out, "w") as f:
        f.write(f"# Edits between corpora\n\n{total} edits, {len(edits)} distinct.\n\n")
        f.write("| n | before | after | example |\n|---|---|---|---|\n")
        for (old, new), ex in sorted(edits.items(), key=lambda kv: -len(kv[1])):
            e = ex[0][1].replace("|", "\\|")
            f.write(f"| {len(ex)} | `{old or '∅'}` | `{new or '∅'}` | {e} |\n")
    print(f"{total} edits, {len(edits)} distinct -> {out}")


if __name__ == "__main__":
    main()
