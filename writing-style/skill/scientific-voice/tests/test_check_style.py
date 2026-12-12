"""Synthetic tests for the scientific-voice checker. Run from the repository root:

    python -m unittest discover -s skills/scientific-voice/tests -v
"""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))

import check_style as C  # noqa: E402
import rules as R  # noqa: E402


def scan(text, genre="all_scientific", fmt="md"):
    rep = C.Report()
    C.scan_patterns(text, rep, genre, fmt)
    return rep


# Fictional, author-like paragraph: long varied sentences, UK spelling, no banned words.
CLEAN = (
    "Given the strong negative charge of the channel wall, the electro-osmotic flow is expected "
    "to dominate the transport of small analytes at moderate bias voltages, whereas larger "
    "molecules should be governed chiefly by electrophoresis [1]. Hence, we modelled the "
    "behaviour of three hypothetical analytes over a wide range of ionic strengths (i.e., from "
    "low to physiological salt concentrations). Note that the simulations neglect any "
    "conformational change of the analyte. Even though this approximation is crude, it allows "
    "the relative contributions of the forces to be compared directly, which is the main "
    "purpose of this section."
)


class PatternTests(unittest.TestCase):
    def test_clean_text_has_no_errors(self):
        self.assertEqual(scan(CLEAN).errors, [])

    def test_banned_word_is_error(self):
        rep = scan("We delve into the pivotal role of charge.")
        self.assertEqual(len([e for e in rep.errors if "banned" in e]), 2)

    def test_grant_mode_allows_erc_vocabulary(self):
        text = "This groundbreaking and transformative project will harness new tools."
        sci = [e for e in scan(text).errors if "banned" in e]
        grant = [e for e in scan(text, genre="grant").errors if "banned" in e]
        self.assertEqual(len(sci), 3)
        self.assertEqual(len(grant), 1)  # 'harness' stays banned in grants

    def test_us_spelling_flagged_uk_accepted(self):
        self.assertTrue(any("behaviour" in e for e in scan("The behavior was modeled.").errors))
        self.assertEqual([e for e in scan("The behaviour was modelled towards the centre.").errors
                          if "spelling" in e], [])

    def test_latex_unit_macros_are_not_spelling_errors(self):
        rep = scan(r"A pore of \SI{2}{\nano\meter} at 10 \angstrom.", fmt="tex")
        self.assertFalse(any("metre" in x or "ångström" in x for x in rep.errors + rep.warnings))

    def test_recurring_author_errors(self):
        text = ("This results into a shift. The data was noisy. The transport of ions through "
                "respectively the cis and trans side gives insights in the mechanism.")
        msgs = " ".join(scan(text).errors)
        for expected in ("result in", "plural", "respectively", "insight"):
            self.assertIn(expected, msgs)

    def test_false_friends_and_prepositions(self):
        text = ("The current rises appreciatively and increases monotonously, a measure for "
                "the increase of the conductance, normalized over the bulk value.")
        msgs = " ".join(scan(text).errors)
        for expected in ("appreciably", "monotonic", "a measure of", "increase/decrease in",
                         "normalized to"):
            self.assertIn(expected, msgs)

    def test_structural_tells(self):
        text = ("It's clear that charge matters — a lot. The pore was a hexamer—a conclusion that "
                "was later revised.")
        rep = scan(text)
        self.assertTrue(any("contraction" in e for e in rep.errors))
        self.assertTrue(any("spaced dash" in w for w in rep.warnings))
        self.assertTrue(any("appositive" in w for w in rep.warnings))


class ContentTests(unittest.TestCase):
    ORIG = r"The dwell time increased 10-fold at $V = -35$ mV~\cite{a,b} (\cref{fig:x})."

    def lost(self, draft):
        rep = C.Report()
        C.check_content(self.ORIG, draft, "tex", rep)
        return rep.errors

    def test_preserved(self):
        self.assertEqual(self.lost(r"At $V = -35$ mV, the dwell time rose 10-fold~\cite{a,b} (\cref{fig:x})."), [])

    def test_lost_citation_number_and_math(self):
        errs = " ".join(self.lost(r"The dwell time increased 12-fold~\cite{a} (\cref{fig:x})."))
        for expected in ("cite:b", "number:10", "math:V=-35"):
            self.assertIn(expected, errs)


class MetricTests(unittest.TestCase):
    def test_short_uniform_sentences_warn(self):
        para = " ".join(["The pore is charged.", "Ions move through it.", "Water follows them.",
                         "The flow is strong.", "Proteins are dragged along."] * 12)  # >120 words
        rep = C.Report()
        fp = json.loads((SCRIPTS / "fingerprint.json").read_text())
        C.check_metrics([para], fp, "results", rep, para.lower())
        self.assertTrue(any("sentence length" in w for w in rep.warnings))


class CliTests(unittest.TestCase):
    def test_cli_exit_codes(self):
        with tempfile.TemporaryDirectory() as d:
            good, bad = Path(d, "good.md"), Path(d, "bad.md")
            good.write_text(CLEAN, encoding="utf-8")
            bad.write_text("We leverage a seamless approach.", encoding="utf-8")
            run = lambda p: subprocess.run([sys.executable, str(SCRIPTS / "check_style.py"), str(p)],
                                           capture_output=True, text=True, encoding="utf-8")
            self.assertEqual(run(good).returncode, 0)
            self.assertEqual(run(bad).returncode, 1)


if __name__ == "__main__":
    unittest.main()
