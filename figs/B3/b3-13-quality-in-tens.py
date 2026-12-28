"""B3, Chapter 13, fig:sqc-quality. The share of reads of 150 letters without a fault, (1 - 10^(-Q/10))^150."""

from _b3_01 import plot, words
from _b3_12 import SHORT_ONE, page
from chb.figlib import FULL, figure


@figure("b3-13-quality-in-tens", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="A curve in the form of an S. It gives the percent of reads without a fault against the quality from 10 to 50. At Q10 it is zero, at Q20 it is 22, at Q30 it is 86 and at Q40 it is 99 percent.")
def quality(c):
    page(c, FULL, 2.6)
    at = plot(c, 1.6, 1.15, 8.6, 4.6, (10, 50), (0, 100), [10, 20, 30, 40, 50], [0, 25, 50, 75, 100], "quality of each letter", "reads without a fault, percent",
              xwords=["Q10", "Q20", "Q30", "Q40", "Q50"])

    def share(q):
        return 100 * (1 - 10 ** (-q / 10)) ** 150
    c.path([at(q / 2, share(q / 2)) for q in range(20, 101)], color=SHORT_ONE, width=2.0)
    for q in (10, 20, 30, 40):
        p = at(q, share(q))
        c.circle(p, 0.1, fill=SHORT_ONE, color="white", width=0.8)
        words(c, p[0] + 0.15, p[1] + (0.3 if q == 10 else -0.28), f"{share(q):.0f}", "right", SHORT_ONE)
    words(c, 10.5, 4.6, "reads of 150 letters", "right", "mutedtext")
