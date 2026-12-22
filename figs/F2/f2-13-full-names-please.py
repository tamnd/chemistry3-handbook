"""F2, Chapter 13, fig:was-full-names. Four entries that only their writer understands, and what they should say."""

from _f2_01 import HOT
from _f2_13 import GOOD, words

from chb.figlib import FULL, figure

PAIRS = [("org. waste", "acetone and hexane"), ("EtOH", "ethanol"), ("cleaner X-20", "sodium hydroxide in water"), ("the stuff from Monday", "copper sulfate in water")]


@figure("f2-13-full-names-please", size=(0.9 * FULL, 2.0), kind="drawing",
        alt="Four pairs of entries on a waste label. Org. waste is struck out and becomes acetone and hexane. EtOH becomes ethanol. Cleaner X-20 becomes sodium hydroxide in water. "
            "The stuff from Monday becomes copper sulfate in water.")
def names(c):
    c.view(0, 12.06, 0, 5.3)
    for i, (bad, good) in enumerate(PAIRS):
        y = 4.65 - 1.28 * i
        c.rounded_rect(0.2, y - 0.45, 4.8, y + 0.45, 0.08, color=HOT, width=0.9)
        words(c, 2.5, y, r"\textit{" + bad + "}", color=HOT)
        half = 0.085 * len(bad) + 0.2
        c.segment((2.5 - half, y - 0.02), (2.5 + half, y + 0.04), color=HOT, width=1.4)
        c.arrow((4.95, y), (6.15, y), width=1.2)
        c.rounded_rect(6.3, y - 0.45, 11.86, y + 0.45, 0.08, color=GOOD, width=0.9)
        words(c, 9.08, y, good, color=GOOD)
