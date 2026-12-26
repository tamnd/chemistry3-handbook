"""B1, Chapter 8, fig:mmk-line-plot. The same five rates with the same doubt, as a curve and as a straight line of reciprocals."""

import numpy as np
from _b1 import PROTEIN, page
from _b1_03 import graph
from _b1_08 import dot, law, line, plain
from chb.figlib import FULL, figure

RATES = ((20.8, 0.45), (41.6, 0.52), (83.0, 0.68), (166.7, 0.69), (333.0, 0.75))
DOUBT = 0.04


def whisker(c, p, low, high):
    c.segment((p[0], low[1]), (p[0], high[1]), width=1.3)
    for q in (low, high):
        c.segment((p[0] - 0.09, q[1]), (p[0] + 0.09, q[1]), width=1.3)


@figure("b1-08-straight-line-plot", size=(FULL, 2.8), kind="graph",
        alt="Two graphs. Left, five dots with equal bars of doubt along a curve. Right, one over the rate against one over the substrate: the five dots lie near a straight line, four of them "
            "crowded at the left with short bars, and the fifth far to the right with a bar three times as long.")
def draw(c):
    page(c, FULL, 2.8)
    left = graph(c, 1.15, 1.35, 5.0, 4.85, (0, 350), (0, 0.9), (0, 100, 200, 300), (0, 0.2, 0.4, 0.6, 0.8), r"$[\mathrm{S}]$ in mmol/L", r"$r$ in mmol/(L min)", fx=plain, fy=plain)
    right = graph(c, 7.95, 1.35, 5.0, 4.85, (0, 0.055), (0, 2.8), (0, 0.02, 0.04), (0, 0.5, 1, 1.5, 2, 2.5), r"$1/[\mathrm{S}]$ in L/mmol", r"$1/r$ in L min/mmol", fx=plain, fy=plain)
    s, r = np.array(RATES).T
    b, a = np.polyfit(1 / s, 1 / r, 1)
    top, km = 1 / a, b / a
    assert 0.7 < top < 0.85 and 10 < km < 20
    line(c, left, lambda v: law(v, km, top), 0, 350, PROTEIN, 1.8, power=2)
    c.segment(right(0, a), right(0.055, a + 0.055 * b), color=PROTEIN, width=1.8)
    longest = [1 / (y - DOUBT) - 1 / (y + DOUBT) for y in r]
    assert longest[0] > 2.7 * longest[-1]
    for x, y in RATES:
        whisker(c, left(x, y), left(x, y - DOUBT), left(x, y + DOUBT))
        dot(c, left(x, y), "ink", 0.1)
        whisker(c, right(1 / x, 1 / y), right(1 / x, 1 / (y + DOUBT)), right(1 / x, 1 / (y - DOUBT)))
        dot(c, right(1 / x, 1 / y), "ink", 0.1)
