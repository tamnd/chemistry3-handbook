"""S15, Chapter 2, fig:doz-how-long-to-count. The time to count one mole, on a line of powers of ten."""

from _s15 import MARK, page, powers
from _s15_02 import N_A, YEAR, words

from chb.figlib import FULL, figure

ONE = N_A / YEAR
WHO = ((ONE, ["one person", "1.9 × 10¹⁶ years"], 1), (ONE / 1e8, ["100 million people", "190 million years"], -1), (ONE / 8.2e9, ["all people", "2.3 million years"], 1))
assert round(ONE / 1e16, 1) == 1.9 and round(ONE / 1e8 / 1e8, 1) == 1.9 and round(ONE / 8.2e9 / 1e6, 1) == 2.3


@figure("s15-02-how-long-to-count", size=(FULL, 1.85), kind="graph",
        alt="A line of powers of ten from 1 year to ten to the 17 years. A long life of 100 years stands at the left. All people together need 2.3 million years, 100 million people need "
            "190 million years, and one person needs 1.9 times ten to the 16 years.")
def times(c):
    page(c, FULL, 1.85)
    at = powers(c, 0.5, 12.7, 2.35, 0, 17, every=2)
    for value, lines, side in (*WHO, (100, ["a long life", "100 years"], -1)):
        x = at(value)
        c.circle((x, 2.35), 0.1, color=MARK, fill=MARK, width=0.4)
        if side > 0:
            c.segment((x, 2.45), (x, 3.2), color=MARK, width=0.7)
            u = min(x, 11.7)
            words(c, u, 3.95, lines, pos="center")
        else:
            c.segment((x, 1.69), (x, 1.35), color=MARK, width=0.7)
            words(c, x, 1.0, lines, pos="center")
    c.text((13.35, 1.75), "years", pos="left", gap=0)
