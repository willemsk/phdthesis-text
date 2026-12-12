#!/usr/bin/env python3
"""Stylometric measurements shared by the fingerprint builder and the checker.

Standard library only, so the skill stays portable.
"""

import re
import statistics as st

ABBREV = ["i.e.", "e.g.", "et al.", "etc.", "ref.", "refs.", "Fig.", "Figs.", "Eq.", "Eqs.",
          "Dr.", "vs.", "cf.", "approx.", "ca.", "No.", "Sec.", "resp."]

CONNECTIVES = [
    "moreover", "however", "additionally", "furthermore", "in addition", "hence", "thus",
    "therefore", "consequently", "indeed", "note that", "nevertheless", "nonetheless",
    "as such", "to this end", "in contrast", "by contrast", "whereas", "although",
    "notably", "importantly", "interestingly", "specifically", "in particular",
    "for example", "for instance", "finally", "first", "second", "similarly", "likewise",
    "alternatively", "in other words", "that is", "as a result", "overall", "in summary",
    "taken together", "because", "since", "while", "yet", "instead", "rather",
]

HEDGES = ["may", "might", "could", "likely", "unlikely", "possibly", "possible", "suggest",
          "suggests", "suggesting", "appear", "appears", "seem", "seems", "approximately",
          "roughly", "presumably", "probably", "potentially", "to some extent", "relatively",
          "somewhat", "partially", "largely", "typically", "generally", "often", "can"]

INTENSIFIERS = ["very", "highly", "extremely", "significantly", "clearly", "strongly",
                "particularly", "remarkably", "substantially", "dramatically", "greatly",
                "considerably", "entirely", "fully", "truly", "inherently", "intrinsically"]

# Words and phrases strongly associated with LLM prose. Counted per 10k words.
LLM_TELLS = [
    "delve", "delves", "delving", "crucial", "crucially", "pivotal", "underscore", "underscores",
    "underscoring", "leverage", "leverages", "leveraging", "seamless", "seamlessly",
    "transformative", "groundbreaking", "unprecedented", "paradigm", "landscape", "holistic",
    "robust", "robustly", "cutting-edge", "unlock", "unlocks", "unlocking", "harness",
    "harnessing", "realm", "tapestry", "intricate", "intricacies", "nuanced", "multifaceted",
    "comprehensive", "showcase", "showcases", "showcasing", "foster", "fosters", "fostering",
    "streamline", "elucidate", "elucidates", "facilitate", "facilitates", "facilitating",
    "utilize", "utilizes", "utilizing", "utilization", "endeavor", "endeavour", "embark",
    "navigate", "navigating", "testament", "vital", "key", "invaluable", "notably",
    "paramount", "profound", "profoundly", "meticulous", "meticulously", "commendable",
    "noteworthy", "garner", "garnered", "bolster", "bolsters", "spearhead", "synergy",
    "synergistic", "game-changer", "game-changing", "revolutionize", "revolutionizing",
    "empower", "empowers", "empowering", "enhance", "enhances", "enhancing", "novel",
    "valuable insights", "shed light", "sheds light", "plays a crucial role",
    "plays a key role", "plays a pivotal role", "in the realm of", "it is worth noting",
    "it is important to note", "not only", "a wide range of", "a myriad of", "myriad",
    "in conclusion", "overall,", "ultimately", "furthermore",
]

SPELLING_PAIRS = [
    (r"\b\w+iz(e|es|ed|ing|ation|ations)\b",
     r"\b(?!(?:precis|ris|aris|compris|nois|otherwis|likewis|rais|surpris|promis|expertis|exercis|advis|devis|revis|supervis|wis|concis|premis|prais|cruis|dis|vis|pois|bruis|chais|televis|improvis|franchis|merchandis|enterpris|demis|despis|incis|excis)(?:e|es|ed|ing|ation|ations)\b)\w+is(e|es|ed|ing|ation|ations)\b",
     "-ize vs -ise"),
    (r"\b(behavior|color|favor|honor|labor)\w*", r"\b(behaviour|colour|favour|honour|labour)\w*", "-or vs -our"),
    (r"\bmodeling\b|\bmodeled\b|\blabeling\b|\blabeled\b", r"\bmodelling\b|\bmodelled\b|\blabelling\b|\blabelled\b", "single vs double l"),
    (r"\btoward\b", r"\btowards\b", "toward vs towards"),
    (r"\banalyz\w*", r"\banalys(e|es|ed|ing)\b", "analyze vs analyse"),
    (r"\bcenter\w*", r"\bcentre\w*", "center vs centre"),
]

PASSIVE = re.compile(r"\b(is|are|was|were|be|been|being)\s+(\w+ly\s+)?(\w+ed|\w+en|made|built|shown|found|known|seen|done|given|taken|held|set|put)\b", re.I)


def protect(text):
    for a in ABBREV:
        text = text.replace(a, a.replace(".", "§"))
    # Decimal numbers and initials
    text = re.sub(r"(\d)\.(\d)", r"\1§\2", text)
    text = re.sub(r"\b([A-Z])\.\s(?=[A-Z])", r"\1§ ", text)
    return text


def sentences(paragraph):
    t = protect(paragraph)
    parts = re.split(r"(?<=[.?!])[”’)]?\s+(?=[A-Z“‘(\[])", t)
    return [p.replace("§", ".").strip() for p in parts if len(p.split()) >= 3]


def words(text):
    return re.findall(r"\[\w+\]|[A-Za-zÀ-ÿα-ω][\w’'-]*", text)


def count_terms(text_lower, terms):
    out = {}
    for t in terms:
        pat = r"(?<![\w-])" + re.escape(t) + r"(?![\w-])"
        out[t] = len(re.findall(pat, text_lower))
    return out


def pct(vals, q):
    if not vals:
        return 0
    s = sorted(vals)
    k = (len(s) - 1) * q
    lo, hi = int(k), min(int(k) + 1, len(s) - 1)
    return s[lo] + (s[hi] - s[lo]) * (k - lo)


def measure(paragraphs):
    """Return a dict of metrics for a list of paragraph strings."""
    sents = [s for p in paragraphs for s in sentences(p)]
    slen = [len(words(s)) for s in sents]
    text = "\n\n".join(paragraphs)
    low = text.lower()
    W = max(len(words(text)), 1)
    per_k = lambda n: round(1000 * n / W, 2)
    para_sents = [len(sentences(p)) for p in paragraphs]
    para_words = [len(words(p)) for p in paragraphs]
    diffs = [abs(a - b) for a, b in zip(slen, slen[1:])]
    starts = [words(s)[0].lower() for s in sents if words(s)]

    conn = count_terms(low, CONNECTIVES)
    sent_initial_conn = sum(1 for s in sents if re.match(
        r"(" + "|".join(re.escape(c) for c in CONNECTIVES) + r")\b", s.lower()))
    tells = count_terms(low, LLM_TELLS)
    spelling = {}
    for us, uk, name in SPELLING_PAIRS:
        spelling[name] = {"us": len(re.findall(us, low)), "uk": len(re.findall(uk, low))}
    lists3 = re.findall(r"\w+, [\w\s-]+?,? (and|or) \w+", text)
    oxford = len(re.findall(r", [\w\s-]{1,30}, (and|or) ", text))
    non_oxford = len(re.findall(r", [\w\s-]{1,30}[^,] (and|or) [\w-]+[.,;]", text))

    return {
        "words": W,
        "sentences": len(sents),
        "paragraphs": len(paragraphs),
        "sentence_length": {
            "mean": round(st.mean(slen), 1) if slen else 0,
            "sd": round(st.pstdev(slen), 1) if slen else 0,
            "p10": round(pct(slen, .1), 1), "p50": round(pct(slen, .5), 1),
            "p90": round(pct(slen, .9), 1),
            "share_short_lt12": round(sum(l < 12 for l in slen) / max(len(slen), 1), 3),
            "share_long_gt40": round(sum(l > 40 for l in slen) / max(len(slen), 1), 3),
            "mean_abs_diff_consecutive": round(st.mean(diffs), 1) if diffs else 0,
        },
        "paragraph": {
            "sentences_mean": round(st.mean(para_sents), 1) if para_sents else 0,
            "words_mean": round(st.mean(para_words), 1) if para_words else 0,
            "words_p10": round(pct(para_words, .1)), "words_p90": round(pct(para_words, .9)),
        },
        "per_1000_words": {
            "comma": per_k(text.count(",")),
            "semicolon": per_k(text.count(";")),
            "colon": per_k(text.count(":")),
            "em_dash": per_k(text.count("—")),
            "en_dash": per_k(text.count("–")),
            "parenthesis": per_k(text.count("(")),
            "quote_marks": per_k(text.count("‘") + text.count("“")),
            "question": per_k(text.count("?")),
            "exclamation": per_k(text.count("!")),
            "we": per_k(len(re.findall(r"\bwe\b", low))),
            "our": per_k(len(re.findall(r"\b(our|us)\b", low))),
            "i": per_k(len(re.findall(r"\b(I|my|me)\b", text))),
            "passive": per_k(len(PASSIVE.findall(text))),
            "hedges": per_k(sum(count_terms(low, HEDGES).values())),
            "intensifiers": per_k(sum(count_terms(low, INTENSIFIERS).values())),
            "citations": per_k(text.count("[CIT]")),
            "contractions": per_k(len(re.findall(r"\b\w+n[’']t\b|\b(it|that|there|here|what|who|we|they|you|i)[’'](s|re|ve|ll|d|m)\b", low))),
            "ie": per_k(low.count("i.e.")), "eg": per_k(low.count("e.g.")),
        },
        "sentence_initial_connective_share": round(sent_initial_conn / max(len(sents), 1), 3),
        "connectives_per_1000": {k: per_k(v) for k, v in sorted(conn.items(), key=lambda kv: -kv[1]) if v},
        "sentence_starts_top": dict(__import__("collections").Counter(starts).most_common(25)),
        "hedges_per_1000": {k: per_k(v) for k, v in sorted(count_terms(low, HEDGES).items(), key=lambda kv: -kv[1]) if v},
        "intensifiers_per_1000": {k: per_k(v) for k, v in sorted(count_terms(low, INTENSIFIERS).items(), key=lambda kv: -kv[1]) if v},
        "llm_tells_per_10k": round(10000 * sum(tells.values()) / W, 1),
        "llm_tells_found": {k: v for k, v in sorted(tells.items(), key=lambda kv: -kv[1]) if v},
        "spelling": spelling,
        "oxford_comma": {"with": oxford, "without": non_oxford},
    }
