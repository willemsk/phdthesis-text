#!/usr/bin/env python3
"""Extract prose from grant-proposal LaTeX files at a given git revision.

Usage: python3 extract_grant.py <grant-repo> <rev> <out.jsonl> file.tex [file.tex ...]

Text before the first \\subsection (template guidance) is dropped, except in files named *summary*.
"""

import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent)); sys.path.insert(0, str(Path(__file__).parent.parent / "skill/scientific-voice/scripts"))
from extract_corpus import latex_to_text, paragraphs  # noqa: E402



def main():
    repo, rev, out = sys.argv[1:4]
    files = sys.argv[4:]
    if not files:
        sys.exit(__doc__)
    rows = []
    for f in files:
        r = subprocess.run(["git", "-C", repo, "show", f"{rev}:{f}"], capture_output=True, text=True)
        if r.returncode:
            continue
        src = r.stdout
        if "summary" not in f:
            m = re.search(r"\\subsection\{", src)
            src = src[m.start():] if m else src
        text = latex_to_text(src, {}, {}, [])
        for p in paragraphs(text, f.replace(".tex", ""), "grant"):
            rows.append(p)
    with open(out, "w") as fh:
        for p in rows:
            fh.write(json.dumps(p, ensure_ascii=False) + "\n")
    print(f"{rev}: {len(rows)} paragraphs, {sum(len(p['text'].split()) for p in rows)} words -> {out}")


if __name__ == "__main__":
    main()
