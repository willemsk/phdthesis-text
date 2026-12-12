#!/usr/bin/env python3
"""Check a draft against the author's measured writing style.

Usage:
  python3 check_style.py DRAFT [--original ORIG] [--genre GENRE] [--json]

DRAFT/ORIG: .tex, .md or .txt (use - for stdin). GENRE: review, introduction,
methods, results, conclusion, abstract, aims, appendix, caption, grant
(default: all_scientific). With --original, the checker also verifies that
numbers, citations, cross-references and inline math survived the rewrite.

Exit code: 0 = no errors, 1 = errors found (warnings never fail).
Standard library only.
"""

import argparse
import collections
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import rules as R  # noqa: E402
from stylometry import count_terms, measure, sentences, words  # noqa: E402

# ---------------------------------------------------------------- input ----


def read(path):
    return sys.stdin.read() if path == "-" else Path(path).read_text(encoding="utf-8")


def find_balanced(s, i):
    depth = 0
    for j in range(i, len(s)):
        if s[j] == "{":
            depth += 1
        elif s[j] == "}":
            depth -= 1
            if depth == 0:
                return j + 1
    return len(s)


def clean(text, fmt):
    """Return prose paragraphs with placeholders, for the metrics only."""
    if fmt == "tex":
        t = re.sub(r"(?<!\\)%.*", "", text)
        t = re.sub(r"\\begin\{(equation|align|gather|multline|eqnarray)\*?\}.*?\\end\{\1\*?\}", " [EQ] ", t, flags=re.S)
        t = re.sub(r"\\begin\{(figure|table)\*?\}.*?\\end\{\1\*?\}", "\n\n", t, flags=re.S)
        t = re.sub(r"\\\[.*?\\\]", " [EQ] ", t, flags=re.S)
        t = re.sub(r"~?\\(cite[pt]?|parencite|textcite)\{[^}]*\}", " [CIT]", t)
        t = re.sub(r"\\(c|C|auto|eq|sub)?ref\{[^}]*\}", "[REF]", t)
        t = re.sub(r"\\SIrange\{[^}]*\}\{[^}]*\}\{[^}]*\}|\\SI\{[^}]*\}\{[^}]*\}", "[QTY]", t)
        t = re.sub(r"\\(ie|eg)\b", lambda m: "i.e.," if m.group(1) == "ie" else "e.g.,", t)
        t = re.sub(r"(?<!\\)\$.*?(?<!\\)\$", "[MATH]", t, flags=re.S)
        t = re.sub(r"\\(section|subsection|subsubsection|paragraph|chapter)\*?\{[^}]*\}", "\n\n", t)
        t = re.sub(r"\\item\b", "\n\n", t)
        t = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?", "", t)
        t = t.replace("{", "").replace("}", "").replace("~", " ").replace("---", "—").replace("--", "–")
        t = t.replace("``", "“").replace("''", "”")
    else:
        t = re.sub(r"^#+ .*$", "\n", text, flags=re.M)
        t = re.sub(r"\[\d+(?:[-–,]\s*\d+)*\]|\[@[^\]]+\]", "[CIT]", t)
        t = re.sub(r"\([A-Z][A-Za-z-]+( et al\.)?,? \d{4}[a-z]?(; [^)]+)?\)", "[CIT]", t)
        t = re.sub(r"\$[^$]+\$", "[MATH]", t)
        t = re.sub(r"[*_`]", "", t)
    paras = [" ".join(p.split()) for p in re.split(r"\n\s*\n", t)]
    return [p for p in paras if len(p.split()) >= 5]


def line_of(text, idx):
    return text.count("\n", 0, idx) + 1


# --------------------------------------------------------------- checks ----

class Report:
    def __init__(self):
        self.errors, self.warnings, self.info = [], [], []

    def err(self, msg):
        self.errors.append(msg)

    def warn(self, msg):
        self.warnings.append(msg)


def scan_patterns(raw, rep, genre, fmt="md"):
    low = raw.lower()

    def hits(pattern, flags=re.I):
        # skip matches that are part of a LaTeX command name (e.g. \meter, \angstrom)
        return [(line_of(raw, m.start()), m.group(0)) for m in re.finditer(pattern, raw, flags)
                if not (m.start() > 0 and raw[m.start() - 1] == "\\")]

    # Banned vocabulary
    allowed = R.GRANT_ALLOWED if genre == "grant" else set()
    for term in R.BANNED:
        if term in allowed:
            continue
        for ln, s in hits(r"(?<![\w-])" + re.escape(term) + r"(?![\w-])"):
            rep.err(f"L{ln} banned word '{s}' (never used by the author)")
    # Recurring personal errors
    for pat, fix in R.ERRORS:
        for ln, s in hits(pat):
            rep.err(f"L{ln} '{s}' -> {fix}")
    # Spelling
    for us, uk in R.UK_SPELLING.items():
        for ln, s in hits(r"\b" + us + r"(s|es|ed|ing)?\b"):
            if s.lower().startswith(uk[:len(us)]) and s.lower().startswith(uk):
                continue
            kind = "check" if us in R.SPELLING_CHECK_ONLY else "UK spelling"
            (rep.warn if kind == "check" else rep.err)(f"L{ln} {kind}: '{s}' -> '{uk}…'")
    for ln, s in hits(r"\b\w+is(e|ed|es|ing|ation)\b"):
        stem = s.lower()
        if re.match(r"(organis|optimis|characteris|minimis|maximis|normalis|stabilis|"
                    r"polymeris|oligomeris|parameteris|visualis|realis|recognis|utilis|"
                    r"emphasis|summaris|generalis|localis|ionis|neutralis|immobilis|"
                    r"functionalis|equilibrat|synthesis)", stem) and not stem.startswith("synthesis"):
            rep.err(f"L{ln} Oxford spelling uses -ize: '{s}'")
    # Structural tells
    for ln, s in hits(R.CONTRACTION.pattern):
        rep.err(f"L{ln} contraction '{s}'")
    for ln, s in hits(R.SPACED_DASH.pattern, 0):
        rep.warn(f"L{ln} spaced dash '{s}': the author writes em dashes without spaces (word—word)")
    for ln, s in hits(R.NOT_JUST_BUT.pattern):
        rep.warn(f"L{ln} 'not just/only X, but Y' construction: LLM-typical, rephrase")
    for ln, s in hits(R.COMMENT_APPOSITIVE.pattern):
        rep.warn(f"L{ln} commenting appositive '{s}…': AI flow device; state it as a plain clause or sentence")
    for ln, s in hits(R.DOUBLE_QUOTED_TERM.pattern, 0):
        rep.warn(f"L{ln} {s}: the author marks coined terms with single quotes (‘…’)")
    if fmt != "tex" and R.BULLET.search(raw) and genre not in ("grant", "caption"):
        rep.warn("bullet or numbered list lines found: the author integrates enumerations "
                 "into sentences, e.g., '(1) …, (2) …, and (3) …'")


def check_metrics(paras, fp, genre, rep, raw_low):
    g = fp.get(genre) or fp["all_scientific"]
    m = measure(paras)
    W = m["words"]
    if W < 120:
        rep.info.append(f"only {W} words: metrics are too noisy, skipped")
        return m
    s, gs = m["sentence_length"], g["sentence_length"]
    win = g.get("windows") or fp["all_scientific"]["windows"]
    lo, hi = win["sentence_mean_p05"], win["sentence_mean_p95"]
    if not lo <= s["mean"] <= hi:
        rep.warn(f"mean sentence length {s['mean']} words; author ({genre}) {lo}–{hi}")
    if s["sd"] < win["sentence_sd_p05"]:
        rep.warn(f"sentence lengths too uniform (SD {s['sd']}; author ≥ {win['sentence_sd_p05']}). "
                 "Mix long, clause-rich sentences with a few short ones")
    if s["share_short_lt12"] > max(0.15, 3 * gs["share_short_lt12"]):
        rep.warn(f"{s['share_short_lt12']:.0%} of sentences under 12 words; author {gs['share_short_lt12']:.0%}")
    pg = m["paragraph"]["words_mean"]
    if len(paras) >= 3 and pg < 0.5 * g["paragraph"]["words_mean"]:
        rep.warn(f"paragraphs average {pg} words; author ~{g['paragraph']['words_mean']}")
    a, b = m["per_1000_words"], g["per_1000_words"]
    for k, label in [("passive", "passive constructions"), ("hedges", "hedges"),
                     ("we", "'we'"), ("i", "'I'"), ("intensifiers", "intensifiers"),
                     ("semicolon", "semicolons"), ("em_dash", "em dashes"),
                     ("parenthesis", "parentheses"), ("question", "questions")]:
        if genre == "grant" and k in ("we", "i"):
            continue  # grants switch between 'I' (PI) and 'we' (team) by design
        mine, ref = a[k], b[k]
        count = round(mine * W / 1000)
        expected = ref * W / 1000
        # rates on short texts are noisy: require an absolute excess of at least 3 occurrences
        if count >= 3 and count > 2.5 * expected + 2:
            rep.warn(f"{label}: {count}× ({mine}/1000 words); author ({genre}) {ref}/1000 words")
        elif W > 400 and expected >= 4 and count < 0.3 * expected:
            rep.warn(f"{label}: only {count}× ({mine}/1000 words); author ({genre}) {ref}/1000 words")
    # Rate-limited vocabulary
    rl = count_terms(raw_low, list(R.RATE_LIMITED))
    for t, n in rl.items():
        if genre == "grant" and t in R.GRANT_ALLOWED:
            continue
        expected = R.RATE_LIMITED[t] * W / 1000
        if n >= 2 and n > 3 * expected + 1:
            rep.warn(f"'{t}' ×{n}: author uses it ~{R.RATE_LIMITED[t]}/1000 words (expected ≤{expected:.1f} here)")
    # Paragraph openers and closers
    for i, p in enumerate(paras):
        ss = sentences(p)
        if len(ss) >= 3 and R.SUMMARY_OPENERS.match(ss[-1]):
            rep.warn(f"paragraph {i + 1} ends on a summary sentence ('{ss[-1][:40]}…'): the author "
                     "rarely closes paragraphs with a recap")
    emph = sum(1 for p in paras for x in sentences(p) if R.EMPHATIC_OPENERS.match(x))
    if emph >= 2 and emph / max(m["sentences"], 1) > 0.05:
        rep.warn(f"{emph} sentences open with Importantly/Notably/Interestingly…: author ~1 per 100")
    pref = count_terms(raw_low, ["hence", "note that", "given", "whereas", "even though"])
    if W > 400 and sum(pref.values()) == 0:
        rep.info.append("none of the author's signature connectives (hence, note that, given, "
                        "whereas, even though) appear; consider whether one fits naturally")
    return m


# ---------------------------------------------------- content preservation --

def anchors(raw, fmt):
    """Extract facts that a rewrite must keep."""
    out = collections.Counter()
    t = raw
    for m in re.finditer(r"\\(?:cite[pt]?|parencite|textcite)\{([^}]*)\}", t):
        for k in m.group(1).split(","):
            out["cite:" + k.strip()] += 1
    t = re.sub(r"\\(?:cite[pt]?|parencite|textcite)\{[^}]*\}", " ", t)
    for m in re.finditer(r"\\(?:c|C|auto|eq|sub)?ref\{([^}]*)\}", t):
        for k in m.group(1).split(","):
            out["ref:" + k.strip()] += 1
    t = re.sub(r"\\(?:c|C|auto|eq|sub)?ref\{[^}]*\}|\\label\{[^}]*\}", " ", t)
    for m in re.finditer(r"(?<!\\)\$(.+?)(?<!\\)\$", t, flags=re.S):
        out["math:" + re.sub(r"\s+", "", m.group(1))] += 1
    t = re.sub(r"(?<!\\)\$.+?(?<!\\)\$", " ", t, flags=re.S)
    for m in re.finditer(r"\[(\d+(?:[-–,]\s*\d+)*)\]", t):
        out["cite:[" + re.sub(r"\s", "", m.group(1)) + "]"] += 1
    t = re.sub(r"\[\d+(?:[-–,]\s*\d+)*\]", " ", t)
    for m in re.finditer(r"(?<![\w.])[-−]?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?(?![\w])", t):
        out["number:" + m.group(0).replace("−", "-")] += 1
    return out


def check_content(orig, draft, fmt, rep):
    a, b = anchors(orig, fmt), anchors(draft, fmt)
    missing = a - b
    added = b - a
    for k, n in sorted(missing.items()):
        rep.err(f"content lost: {k}" + (f" (×{n})" if n > 1 else ""))
    for k, n in sorted(added.items()):
        rep.warn(f"content added (check it is correct): {k}" + (f" (×{n})" if n > 1 else ""))


# ------------------------------------------------------------------ main ----

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("draft")
    ap.add_argument("--original")
    ap.add_argument("--genre", default="all_scientific")
    ap.add_argument("--format", choices=["tex", "md", "txt"])
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")  # Windows consoles default to cp1252

    fp = json.loads((HERE / "fingerprint.json").read_text())
    if args.genre not in fp:
        ap.error(f"unknown genre; choose from {', '.join(k for k in fp if not k.startswith('_'))}")
    raw = read(args.draft)
    fmt = args.format or ("tex" if args.draft.endswith(".tex") or "\\begin{" in raw or "\\cite" in raw else "md")

    rep = Report()
    scan_patterns(raw, rep, args.genre, fmt)
    paras = clean(raw, fmt)
    m = check_metrics(paras, fp, args.genre, rep, " ".join(paras).lower())
    if args.original:
        check_content(read(args.original), raw, fmt, rep)

    if args.json:
        print(json.dumps({"errors": rep.errors, "warnings": rep.warnings, "info": rep.info,
                          "metrics": {"words": m["words"], "sentence_length": m["sentence_length"],
                                      "per_1000_words": m["per_1000_words"]}}, indent=1))
    else:
        s = m["sentence_length"]
        g = fp[args.genre]["sentence_length"]
        print(f"genre: {args.genre} | {m['words']} words, {m['sentences']} sentences | "
              f"sentence length {s['mean']}±{s['sd']} (author {g['mean']}±{g['sd']})")
        for title, items in (("ERRORS (fix all)", rep.errors), ("WARNINGS (fix unless the content requires it)", rep.warnings), ("NOTES", rep.info)):
            if items:
                print(f"\n{title}:")
                for x in items:
                    print("  - " + x)
        print("\nRESULT:", "PASS" if not rep.errors and not rep.warnings
              else f"REVISE ({len(rep.errors)} errors, {len(rep.warnings)} warnings)")
    sys.exit(1 if rep.errors else 0)


if __name__ == "__main__":
    main()
