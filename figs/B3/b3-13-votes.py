"""B3, Chapter 13, fig:sqc-votes. The chance that more than half of n independent reads are wrong at a letter, for reads with 1, 5 and 10 percent of errors."""

import math

from _b3_01 import plot, words
from _b3_12 import SHORT_ONE, TO_RIGHT, page
from chb.figlib import FULL, figure


def wrong(n, p):
    return sum(math.comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(n // 2 + 1, n + 1))


@figure("b3-13-votes", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="The chance of a wrong vote on a log scale against the number of reads 1, 3, 5, 7 and 9. Three rows of points fall as nearly straight lines. For reads with 10 percent of errors it goes from one in 10 to about one in 1000, for 5 percent from one in 20 to one in 30,000, and for 1 percent from one in 100 to one in 80 million.")
def votes(c):
    page(c, FULL, 2.9)
    at = plot(c, 2.4, 1.15, 7.8, 5.3, (0.5, 9.5), (-8.5, 0), [1, 3, 5, 7, 9], [0, -2, -4, -6, -8], "number of reads", "chance of a wrong vote",
              ywords=["1", "1 in 100", "1 in 10,000", "1 in a million", "1 in 100 million"])
    for p, ink, t in ((0.1, TO_RIGHT, "10 percent"), (0.05, SHORT_ONE, "5 percent"), (0.01, "#0F6868", "1 percent")):
        q = [at(n, math.log10(wrong(n, p))) for n in (1, 3, 5, 7, 9)]
        c.path(q, color=ink, width=1.2, dash="dashed")
        for m in q:
            c.circle(m, 0.12, fill=ink, color="white", width=0.8)
        words(c, 10.5, q[-1][1], t, "right", ink)
    words(c, 10.5, 6.2, "errors of one read:", "right")
