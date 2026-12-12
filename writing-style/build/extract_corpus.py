#!/usr/bin/env python3
"""Extract clean prose paragraphs from the thesis LaTeX at a given git revision.

Usage:
    python3 extract_corpus.py <git-rev> <out.jsonl> [--repo PATH]

Each output line is one paragraph:
    {"chapter", "section", "subsection", "genre", "kind", "text"}

kind is "prose", "caption" or "item" (a list item).
Citations become [CIT], cross-references [REF], inline math [MATH],
display math [EQ], and quantities (\\SI etc.) [QTY]. Acronyms (\\gls) are
expanded to their short form, \\glsfirst to "long (SHORT)".
"""

import json
import re
import subprocess
import sys
from pathlib import Path

CHAPTERS = {
    # chapter dir -> default genre (None = skip entirely)
    "abstract": "abstract",
    "abstractnl": None,  # Dutch
    "aims": "aims",
    "nanopores": "review",
    "electrostatics": None,  # per-section
    "trapping": None,
    "epnpns": None,
    "transport": None,
    "conclusion": "conclusion",
    "preface": "preface",
    "trapping_appendix": "appendix",
    "epnpns_appendix": "appendix",
    "transport_appendix": "appendix",
    "curriculum": "SKIP",
    "publications": "SKIP",
}

SECTION_GENRES = [
    (r"^abstract$", "abstract"),
    (r"introduction", "introduction"),
    (r"method|model|materials|parameteri|construction|mathematical", "methods"),
    (r"results|discussion", "results"),
    (r"conclusion|summary", "conclusion"),
]

DISPLAY_MATH = ["equation", "equation*", "align", "align*", "gather", "gather*",
                "multline", "multline*", "eqnarray", "eqnarray*", "subequations"]
FLOATS = ["figure", "figure*", "table", "table*", "SCfigure", "wrapfigure"]
DROP_ENVS = ["shaded", "tikzpicture", "tabular", "tabularx", "minipage",
             "lstlisting", "verbatim", "center"]


BOILERPLATE = re.compile(
    r"own work|entirely written|were adapted from|was adapted from|was published as|"
    r"were performed by|was performed by|permissions related|original manuscript|"
    r"was derived by|equal contribution", re.I)


def git_show(repo, rev, path):
    return subprocess.run(["git", "-C", repo, "show", f"{rev}:{path}"],
                          capture_output=True, text=True, check=True).stdout


def match_brace(s, i):
    """s[i] == '{'; return index just past the matching '}'."""
    depth = 0
    while i < len(s):
        c = s[i]
        if c == "\\":
            i += 2
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return i + 1
        i += 1
    return len(s)


def replace_cmd(s, name, nargs, fn, optional=True):
    """Replace \\name[opt]{a1}...{an} with fn(args)."""
    pat = re.compile(r"\\" + re.escape(name) + r"\*?(?![A-Za-z])")
    out, pos = [], 0
    for m in pat.finditer(s):
        if m.start() < pos:
            continue
        j = m.end()
        if optional:
            while j < len(s) and s[j] == "[":
                k = s.find("]", j)
                j = k + 1 if k != -1 else j + 1
        args, ok = [], True
        for _ in range(nargs):
            while j < len(s) and s[j] in " \n":
                j += 1
            if j < len(s) and s[j] == "{":
                k = match_brace(s, j)
                args.append(s[j + 1:k - 1])
                j = k
            else:
                ok = False
                break
        if not ok:
            continue
        out.append(s[pos:m.start()])
        out.append(fn(args))
        pos = j
    out.append(s[pos:])
    return "".join(out)


def strip_comments(s):
    return re.sub(r"(?<!\\)%.*", "", s)


def load_glossary(repo, rev):
    src = strip_comments(git_show(repo, rev, "myglossary.tex"))
    short, long_ = {}, {}
    src2 = replace_cmd(src, "newabbreviation", 3,
                       lambda a: short.setdefault(a[0], a[1]) and long_.setdefault(a[0], a[2]) and "")
    def entry(a):
        m = re.search(r"name=\{(.*?)\}\s*,", a[1], re.S)
        if m:
            short[a[0]] = m.group(1)
        return ""
    replace_cmd(src2, "newglossaryentry", 2, entry)
    return short, long_


def env_pattern(names):
    alt = "|".join(re.escape(n) for n in names)
    return re.compile(r"\\begin\{(" + alt + r")\}.*?\\end\{\1\}", re.S)


def latex_to_text(s, gl_short, gl_long, captions):
    s = strip_comments(s)
    # Epigraphs, quote page, etc.
    s = replace_cmd(s, "epigraphhead", 1, lambda a: "")
    s = replace_cmd(s, "adapRSC", 1, lambda a: "")
    s = replace_cmd(s, "adapACS", 1, lambda a: "")
    # Floats: harvest captions, then drop
    def harvest(m):
        body = m.group(0)
        replace_cmd(body, "caption", 1, lambda a: captions.append(a[0]) or "")
        return "\n\n"
    s = env_pattern(FLOATS).sub(harvest, s)
    s = env_pattern(DISPLAY_MATH).sub(" [EQ] ", s)
    s = re.sub(r"\\\[.*?\\\]", " [EQ] ", s, flags=re.S)
    s = re.sub(r"\$\$.*?\$\$", " [EQ] ", s, flags=re.S)
    s = env_pattern(DROP_ENVS).sub("\n\n", s)
    s = re.sub(r"\\reaction\*?\{", r"\\reactionx{", s)
    s = replace_cmd(s, "reactionx", 1, lambda a: " [EQ] ")
    s = replace_cmd(s, "kineticscheme", 3, lambda a: " [EQ] ")
    # Lists: each item its own paragraph, marked
    s = re.sub(r"\\begin\{(itemize|enumerate|description)\}(\[.*?\])?", "\n\n", s)
    s = re.sub(r"\\end\{(itemize|enumerate|description)\}", "\n\n", s)
    s = re.sub(r"\\item(\[[^\]]*\])?", "\n\n@@ITEM@@ ", s)
    # Headings become markers
    for lvl in ["chapter", "section", "subsection", "subsubsection", "paragraph"]:
        s = replace_cmd(s, lvl, 1, lambda a, lvl=lvl: f"\n\n@@{lvl.upper()}@@ {a[0]}\n\n")
    # References and citations (absorb a preceding ~)
    for c in ["cite", "citep", "citet", "parencite", "textcite"]:
        s = replace_cmd(s, c, 1, lambda a: "[CIT]")
    for c in ["cref", "Cref", "ref", "eqref", "subref", "autoref", "pageref"]:
        s = replace_cmd(s, c, 1, lambda a: "[REF]")
    s = replace_cmd(s, "label", 1, lambda a: "")
    # Quantities
    s = replace_cmd(s, "SIrange", 3, lambda a: "[QTY]")
    s = replace_cmd(s, "mSIrange", 3, lambda a: "[QTY]")
    s = replace_cmd(s, "SIlist", 2, lambda a: "[QTY]")
    s = replace_cmd(s, "SIgrid", 2, lambda a: "[QTY]")
    for c in ["SI", "mSI"]:
        s = replace_cmd(s, c, 2, lambda a: "[QTY]")
    for c in ["si", "msi"]:
        s = replace_cmd(s, c, 1, lambda a: "[UNIT]")
    s = replace_cmd(s, "numrange", 2, lambda a: f"{a[0]}–{a[1]}")
    s = replace_cmd(s, "num", 1, lambda a: a[0])
    s = replace_cmd(s, "pHrange", 2, lambda a: f"pH {a[0]}–{a[1]}")
    s = replace_cmd(s, "pH", 1, lambda a: f"pH {a[0]}")
    s = replace_cmd(s, "pdbid", 1, lambda a: f"PDBID:{a[0]}")
    s = replace_cmd(s, "DHFR", 2, lambda a: f"DHFR{('_' + a[0]) if a[0] else ''}{a[1]}")
    s = replace_cmd(s, "ce", 1, lambda a: a[0])
    # Glossary
    def g(key, plural=False, first=False, cap=False):
        sh = gl_short.get(key, key)
        if first and key in gl_long:
            t = f"{gl_long[key]} ({sh}{'s' if plural else ''})"
        else:
            t = sh + ("s" if plural else "")
        return t[0].upper() + t[1:] if cap else t
    s = replace_cmd(s, "glsfirstplural", 1, lambda a: g(a[0], True, True))
    s = replace_cmd(s, "glsfirst", 1, lambda a: g(a[0], False, True))
    s = replace_cmd(s, "Glsfirst", 1, lambda a: g(a[0], False, True, True))
    s = replace_cmd(s, "glsxtrlong", 1, lambda a: gl_long.get(a[0], a[0]))
    s = replace_cmd(s, "glsxtrshort", 1, lambda a: gl_short.get(a[0], a[0]))
    s = replace_cmd(s, "glspl", 1, lambda a: g(a[0], True))
    s = replace_cmd(s, "Glspl", 1, lambda a: g(a[0], True, cap=True))
    s = replace_cmd(s, "gls", 1, lambda a: g(a[0]))
    s = replace_cmd(s, "Gls", 1, lambda a: g(a[0], cap=True))
    # Inline math
    s = re.sub(r"(?<!\\)\$.*?(?<!\\)\$", "[MATH]", s, flags=re.S)
    s = re.sub(r"\\\(.*?\\\)", "[MATH]", s, flags=re.S)
    # Text macros
    simple = {
        r"\Na": "Na+", r"\Cl": "Cl-", r"\ie": "i.e.,", r"\eg": "e.g.,", r"\etal": "et al.", r"\cisi": "cis",
        r"\transi": "trans", r"\lumen": "lumen", r"\ta": "α", r"\tb": "β",
        r"\textalpha": "α", r"\textbeta": "β", r"\%": "%", r"\&": "&",
        r"\ldots": "...", r"\dots": "...", r"\newpage": "", r"\clearpage": "",
        r"\noindent": "", r"\centering": "", r"\\": "\n\n", r"\par": "\n\n",
    }
    for k in sorted(simple, key=len, reverse=True):
        s = re.sub(re.escape(k) + r"(?![A-Za-z])\s?", simple[k].replace("\\", r"\\") + ("" if simple[k] in ("", "\n\n") else " "), s)
    # Formatting wrappers: keep content
    for c in ["textit", "emph", "textbf", "textsc", "textrm", "texttt", "code", "text",
              "textsubscript", "textsuperscript", "mbox", "hl", "underline", "url",
              "textup", "textnormal", "footnote"]:
        s = replace_cmd(s, c, 1, lambda a: a[0])
    s = replace_cmd(s, "href", 2, lambda a: a[1])
    s = replace_cmd(s, "vspace", 1, lambda a: "")
    s = replace_cmd(s, "hspace", 1, lambda a: "")
    s = replace_cmd(s, "includegraphics", 1, lambda a: "")
    s = s.replace("\\@", "").replace("\\_", "_")
    # Accents
    s = re.sub(r"\\['`^\"~]\{?([A-Za-z])\}?", r"\1", s)
    # Any remaining command: drop the name, keep braced content
    s = re.sub(r"\\[A-Za-z]+\*?(\[[^\]]*\])?", "", s)
    s = s.replace("{", "").replace("}", "")
    # Typography
    s = s.replace("---", "—").replace("--", "–").replace("``", "“").replace("''", "”")
    s = s.replace("~", " ")
    s = re.sub(r"`([^`'\n]+)'", r"‘\1’", s)
    return s


def paragraphs(text, chapter, base_genre):
    sec = sub = ""
    genre = base_genre
    for block in re.split(r"\n\s*\n", text):
        block = " ".join(block.split())
        if not block:
            continue
        m = re.match(r"@@(CHAPTER|SECTION|SUBSECTION|SUBSUBSECTION|PARAGRAPH)@@ (.*)", block)
        if m:
            lvl, title = m.groups()
            if lvl == "SECTION":
                sec, sub = title, ""
                if base_genre is None:
                    genre = next((gname for pat, gname in SECTION_GENRES
                                  if re.search(pat, title, re.I)), "other")
            elif lvl == "SUBSECTION":
                sub = title
            continue
        kind = "prose"
        if block.startswith("@@ITEM@@"):
            kind = "item"
        block = block.replace("@@ITEM@@", "").strip()
        if BOILERPLATE.search(block) or re.fullmatch(r"“.*”", block):
            continue
        # Skip non-prose debris
        if len(block.split()) < 8 or not re.search(r"[a-z]{3,}.*[.?!:]", block):
            continue
        yield {"chapter": chapter, "section": sec, "subsection": sub,
               "genre": genre or "chapter_intro", "kind": kind, "text": block}


def main():
    rev, out = sys.argv[1], Path(sys.argv[2])
    repo = sys.argv[sys.argv.index("--repo") + 1] if "--repo" in sys.argv else "."
    gl_short, gl_long = load_glossary(repo, rev)
    rows = []
    for chap, genre in CHAPTERS.items():
        if genre == "SKIP":
            continue
        if genre is None and chap == "abstractnl":
            continue
        src = git_show(repo, rev, f"chapters/{chap}/{chap}.tex")
        caps = []
        text = latex_to_text(src, gl_short, gl_long, caps)
        rows.extend(paragraphs(text, chap, genre))
        for c in caps:
            c = " ".join(latex_to_text(c, gl_short, gl_long, []).split())
            if len(c.split()) >= 8:
                rows.append({"chapter": chap, "section": "", "subsection": "",
                             "genre": "caption", "kind": "caption", "text": c})
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"{len(rows)} paragraphs, {sum(len(r['text'].split()) for r in rows)} words -> {out}")


if __name__ == "__main__":
    main()
