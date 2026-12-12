#!/usr/bin/env python3
"""Rank candidate exemplar paragraphs per genre: readable (few placeholders),
typical length, and metrics close to the genre fingerprint."""
import json, sys, re
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); sys.path.insert(0, str(Path(__file__).parent.parent / "skill/scientific-voice/scripts"))
from stylometry import measure

rows = [json.loads(l) for l in open(sys.argv[1])]
fp = json.load(open(sys.argv[2]))
n = int(sys.argv[3]) if len(sys.argv) > 3 else 8
for g in ["review", "introduction", "methods", "results", "conclusion", "abstract", "aims", "caption", "chapter_intro"]:
    f = fp[g]; mu = f["sentence_length"]["mean"]; pw = f["paragraph"]["words_mean"]
    cands = []
    for i, r in enumerate(rows):
        if r["genre"] != g or r["kind"] == "item":
            continue
        t = r["text"]; w = len(t.split())
        ph = len(re.findall(r"\[(MATH|EQ|UNIT|QTY)\]", t))
        if w < 60 or w > 260 or ph > 2 or "[REF]" in t[:20]:
            continue
        m = measure([t]); s = m["sentence_length"]
        if m["sentences"] < 3:
            continue
        score = abs(s["mean"] - mu) / 5 + abs(w - pw) / 80 + ph + (0 if s["sd"] > 6 else 1)
        cands.append((score, i, r["chapter"], w, s["mean"], s["sd"], t))
    cands.sort()
    print(f"\n######## {g}")
    for c in cands[:n]:
        print(f"\n-- id={c[1]} {c[2]} words={c[3]} sl={c[4]} sd={c[5]}\n{c[6]}")
