#!/usr/bin/env python3
"""Build per-genre style fingerprints from an extracted corpus.

Usage: python3 build_fingerprint.py corpus.jsonl fingerprint.json

Groups: "all_scientific" (everything except preface and captions), each genre,
and "caption". Sentence-length percentiles over 300-word windows are added so a
checker can judge whether a short draft is within the normal spread.
"""

import collections
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent)); sys.path.insert(0, str(Path(__file__).parent.parent / "skill/scientific-voice/scripts"))
from stylometry import measure, sentences, words  # noqa: E402


def window_stats(paragraphs, size=300, n=400, seed=0):
    """Distribution of window-level metrics, to set tolerance bands for short drafts."""
    sents = [s for p in paragraphs for s in sentences(p)]
    rnd = random.Random(seed)
    if len(sents) < 20:
        return {}
    means, sds = [], []
    for _ in range(n):
        i = rnd.randrange(len(sents))
        chunk, w = [], 0
        while i < len(sents) and w < size:
            chunk.append(len(words(sents[i])))
            w += chunk[-1]
            i += 1
        if len(chunk) >= 5:
            m = sum(chunk) / len(chunk)
            means.append(m)
            sds.append((sum((x - m) ** 2 for x in chunk) / len(chunk)) ** .5)
    q = lambda v, p: round(sorted(v)[int(p * (len(v) - 1))], 1)
    return {"window_words": size,
            "sentence_mean_p05": q(means, .05), "sentence_mean_p95": q(means, .95),
            "sentence_sd_p05": q(sds, .05), "sentence_sd_p95": q(sds, .95)}


def main():
    rows = [json.loads(l) for l in open(sys.argv[1])]
    groups = collections.defaultdict(list)
    for r in rows:
        g = r["genre"]
        groups[g].append(r["text"])
        if g not in ("preface", "caption"):
            groups["all_scientific"].append(r["text"])
    fp = {}
    for g, paras in sorted(groups.items(), key=lambda kv: -len(kv[1])):
        m = measure(paras)
        m["windows"] = window_stats(paras)
        fp[g] = m
    Path(sys.argv[2]).write_text(json.dumps(fp, indent=1, ensure_ascii=False))
    print(f"{len(fp)} groups -> {sys.argv[2]}")


if __name__ == "__main__":
    main()
