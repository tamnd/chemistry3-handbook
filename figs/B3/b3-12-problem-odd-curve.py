"""B3, Chapter 12, fig:pcr-problem-odd. Two glasses that grow with the factors 1.9 and 1.5 and cross the line 0.1 at cycle 25. Invented for this page."""

import math

from _b3 import WRONG, note
from _b3_01 import plot, words
from _b3_12 import page
from chb.figlib import FULL, figure


@figure("b3-12-problem-odd-curve", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Light above the ground on a log scale from 0.001 to 1 against the cycle. Two straight lines cross the red line at 0.1 at the same point, cycle 25. Line A is steep and comes from 0.001 at cycle 17.8. Line B is flatter and comes from 0.001 at cycle 13.6.")
def odd(c):
    page(c, FULL, 2.7)
    at = plot(c, 1.4, 1.15, 11.6, 4.95, (10, 32), (-3, 0), [10, 12, 14, 16, 18, 20, 22, 24, 25, 26, 28, 30, 32], [-3, -2, -1, 0], "cycle", "light above the ground", ywords=["0.001", "0.01", "0.1", "1"], xwords=["10", "12", "14", "16", "18", "20", "22", "", "25", "", "28", "30", "32"])
    c.segment(at(10, -1), at(32, -1), color=WRONG, width=1.1, dash="dashed")
    for name, f, ink in (("A", 1.9, "#1D4ED8"), ("B", 1.5, "#B45309")):
        s = math.log10(f)
        a, b = 25 - 2 / s, min(32, 25 + 0.85 / s)
        c.segment(at(a, -3), at(b, -1 + (b - 25) * s), color=ink, width=1.9)
        for n in range(math.ceil(a), int(b) + 1):
            c.circle(at(n, -1 + (n - 25) * s), 0.075, fill=ink, color=ink)
        p = at(25 - 1.45 / s, -2.45)
        words(c, p[0] - 0.35, p[1] + 0.12, name, colour=ink)
    words(c, at(10.4, 0)[0], at(0, -0.86)[1], "the line", "right", WRONG)
    note(c, 13.4, 6.4)
