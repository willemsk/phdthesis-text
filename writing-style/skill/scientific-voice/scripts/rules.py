"""Rule tables for check_style.py. Every list here is derived from the author's
corpus (thesis 2020, ~54k words of scientific prose) unless marked otherwise."""

import re

# --- Spelling: UK with Oxford -ize (Nature/RSC house style) -------------------
# US form (regex, lower-case) -> UK replacement. -ize stays; -yze becomes -yse.
UK_SPELLING = {
    r"behavior": "behaviour", r"color": "colour", r"favor": "favour", r"honor": "honour",
    r"labor": "labour", r"neighbor": "neighbour", r"vapor": "vapour", r"rumor": "rumour",
    r"modeling": "modelling", r"modeled": "modelled", r"modeler": "modeller",
    r"labeling": "labelling", r"labeled": "labelled", r"tunneling": "tunnelling",
    r"signaling": "signalling", r"traveling": "travelling", r"traveled": "travelled",
    r"channeling": "channelling", r"fueled": "fuelled", r"canceled": "cancelled",
    r"center": "centre", r"centered": "centred", r"fiber": "fibre", r"liter": "litre",
    r"meter": "metre", r"nanometer": "nanometre", r"micrometer": "micrometre",
    r"millimeter": "millimetre", r"centimeter": "centimetre", r"angstrom": "ångström",
    r"analyze": "analyse", r"analyzed": "analysed", r"analyzes": "analyses",
    r"analyzing": "analysing", r"catalyze": "catalyse", r"catalyzed": "catalysed",
    r"catalyzes": "catalyses", r"hydrolyze": "hydrolyse", r"hydrolyzed": "hydrolysed",
    r"dialyze": "dialyse", r"electrolyze": "electrolyse", r"paralyze": "paralyse",
    r"toward": "towards", r"gray": "grey", r"aluminum": "aluminium", r"defense": "defence",
    r"artifact": "artefact", r"artifacts": "artefacts", r"aging": "ageing",
    r"acknowledgment": "acknowledgement", r"judgment": "judgement", r"skeptical": "sceptical",
    r"program": "programme",  # not for computer programs: checker marks as 'check'
}
SPELLING_CHECK_ONLY = {"program", "meter", "angstrom"}  # context-dependent

# --- Words the author never used in 54k words, but LLMs favour -----------------
BANNED = [
    "delve", "delves", "pivotal", "underscore", "underscores", "underscored",
    "underscoring", "leverage", "leverages", "leveraged", "leveraging", "seamless",
    "seamlessly", "holistic", "cutting-edge", "unlock", "unlocks",
    "unlocking", "harness", "harnesses", "harnessing", "realm", "tapestry", "intricacies",
    "multifaceted", "nuanced", "showcase", "showcases", "showcasing", "foster", "fosters",
    "fostering", "streamline", "streamlines", "embark", "navigate", "navigating",
    "testament", "invaluable", "paramount", "meticulous", "commendable", "noteworthy",
    "garner", "garnered", "bolster", "bolsters", "spearhead", "synergy", "synergistic",
    "game-changer", "game-changing", "revolutionize", "revolutionizing", "revolutionise",
    "empowers", "empowering", "utilizes", "utilizing", "utilization",
    "myriad", "it is worth noting", "in the realm of",
    "plays a pivotal role", "plays a key role", "sheds light",
    "a testament to", "in today's", "ever-evolving", "ever-changing",
    "unprecedented", "transformative", "groundbreaking", "ground-breaking", "paradigm",
    "paradigm shift", "game changer", "deep dive",
    # polished register: 0 uses by the author, decisive AI cues in blind test 1
    "owing to", "markedly", "altogether", "turn our attention", "turns our attention",
    "seeking to", "seek to", "complete understanding", "nowhere is this more evident",
    "stands as", "poised to", "offers a window",
]
# ERC grant proposals: evaluation criteria use these words, so they are allowed there.
GRANT_ALLOWED = {"transformative", "groundbreaking", "ground-breaking", "paradigm",
                 "paradigm shift", "unprecedented", "state-of-the-art"}

# --- Words the author does use, but sparingly; LLMs overuse them ---------------
# value = author's rate per 1000 words (all scientific genres)
RATE_LIMITED = {
    "furthermore": 0.09, "moreover": 0.28, "additionally": 0.32, "thus": 0.22,
    "therefore": 0.19, "notably": 0.15, "crucial": 0.13, "crucially": 0.02,
    "key": 0.17, "novel": 0.11, "comprehensive": 0.09, "enhance": 0.02, "enhances": 0.04,
    "enhancing": 0.04, "robust": 0.02, "importantly": 0.06, "interestingly": 0.19,
    "valuable insights": 0.06, "not only": 0.28, "a wide range of": 0.2,
    "plays a crucial role": 0.04, "ultimately": 0.02, "overall": 0.28, "elucidate": 0.09,
    "significantly": 1.24, "highly": 0.32, "facilitate": 0.02, "vital": 0.02,
    "profound": 0.04, "intricate": 0.02,
    # used once or twice in the thesis: tolerated, but no more than that
    "delving": 0.04, "state-of-the-art": 0.04, "utilize": 0.02, "utilized": 0.04,
    "shed light on": 0.02, "it is important to note": 0.02, "robustly": 0.02,
}

# --- Author's preferred connectives (rate per 1000 words) ----------------------
PREFERRED = {"hence": 1.54, "however": 1.11, "because": 0.85, "whereas": 0.65,
             "note that": 0.63, "rather": 0.58, "for example": 0.54, "even though": 0.8,
             "given": 1.62, "such as": 1.29, "the latter": 0.35, "i.e.,": 2.88}

# --- The author's recurring errors (from the Grammarly diff): fix, never copy --
ERRORS = [
    (r"\bresult(s|ed|ing)? into\b", "result in (not 'into')"),
    (r"\binsights? in\b(?! (the|a|an|this|that|these|our|their|its) (field|area|context|case))",
     "insight(s) into"),
    (r"\bextent with which\b", "the extent to which"),
    (r"\brepresentative for\b", "representative of"),
    (r"\blends? itself (\w+ )?well for\b", "lends itself well to"),
    (r"\bby means of\b", "prefer 'using' or 'with'"),
    (r"\bdue (?!to\b)(?!course\b)\w+", "'due to' (missing 'to')"),
    (r"\ba change of\b", "probably 'a change in'"),
    (r"\b(an? )?(increase|decrease) of (the|its|their)\b", "probably 'increase/decrease in'"),
    (r"\ba measure for\b", "a measure of"),
    (r"\bnormali[sz]ed over\b", "normalized to"),
    (r"\bcomposed out of\b", "composed of"),
    (r"\bnon-monotonous(ly)?\b|\bmonotonous(ly)?\b", "monotonic(ally): monotonous means dull"),
    (r"\bappreciatively\b", "appreciably"),
    (r"\bminorly\b", "slightly"),
    (r"\bcannot be understated\b", "cannot be overstated"),
    (r"\binterspaced\b", "interspersed with"),
    (r"\b(to|be) not the case\b", "not to be the case"),
    (r"\b(?:in|of) the \\cref\b", "no article before \\cref"),
    (r"\b(through|to|of|for|in|by|with|between) respectively\b|\brespectively (the|a|an) ",
     "Dutch word order: put 'respectively' at the end of the clause"),
    (r"\b(do|does|did) not only\b", "Dutch word order: 'not only do/does …' or 'X not only …'"),
    (r"\bon the long term\b", "in the long term"),
    (r"(?<!to )(?<!of )(?<!on )(?<!in )(?<!with )(?<!from )\b(the|these|those|experimental|"
     r"simulated|our|their|no|all|such|this) data (was|is|has)\b", "'data' is plural: were/are/have"),
    (r"\b(concentration|voltage|time|size|charge|ph|temperature|position|distance|state|"
     r"energy|field|frequency|salt|sequence) (dependent|independent)\b",
     "hyphenate compound modifiers before a noun (e.g., 'voltage-dependent')"),
    (r"\bsingle molecule (\w+ing|level|techniques?|sensors?|sensitivity|methods?|studies|"
     r"experiments?|enzymology|resolution|detection)\b", "single-molecule (compound modifier)"),
    (r"\bfirst principles (approach|calculations?|methods?|model)\b", "first-principles"),
    (r"\bwide-spread\b", "widespread"),
    (r"\bone-another\b", "one another"),
    (r"\bnoncovalent\b", "non-covalent"),
    (r"\bhighly (negative|positive) charged\b", "highly negatively/positively charged"),
    (r"\bunsurprising\b", "not surprising"),
    (r"\bmissing atoms where\b|\b(\w+s) where (also|then|subsequently) \w+ed\b",
     "'were' (typo: where/were)"),
    (r"\bmandates to\b", "'mandates the use of' (no 'to')"),
]

# --- Structural LLM tells ----------------------------------------------------
SPACED_DASH = re.compile(r"\w (—|–|--) \w")
CONTRACTION = re.compile(r"\b\w+n['’]t\b|\b(it|that|there|here|what|who|we|they|you|i)['’](s|re|ve|ll|d|m)\b", re.I)
NOT_JUST_BUT = re.compile(r"\bnot (just|merely|simply|only) [^.;]{1,60}?, but\b", re.I)
SUMMARY_OPENERS = re.compile(r"^(overall|together|taken together|in summary|collectively|ultimately|in conclusion|in short|in essence)\b", re.I)
EMPHATIC_OPENERS = re.compile(r"^(importantly|crucially|notably|interestingly|remarkably|strikingly|critically)\b", re.I)
DOUBLE_QUOTED_TERM = re.compile(r"“([^”\s]+(?: [^”\s]+){0,2})”")
BULLET = re.compile(r"^\s*([-*•]|\d+[.)])\s+", re.M)

# Appositive that comments on the preceding clause: an AI flow device (blind test 2)
COMMENT_APPOSITIVE = re.compile(
    r"(—|:)\s*(a|an|the)\s+(\w+\s+)?(conclusion|finding|result|observation|feature|property|"
    r"phenomenon|process|approach|effect|trend|behaviou?r|mechanism|step|strategy|insight|"
    r"limitation|requirement|consequence)\s+(that|which)\b", re.I)
