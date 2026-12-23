"""P3, Chapter 13, fig:sqz-iterate. Guess the mixture, compute the coefficients, and use the answer again."""

import math

from _p3_13 import AMMO, ATM, FEED, HOT, K, PLUM, ROSE, SKY, amounts, dot, lines, lnphis, page, ph, settle, words
from _p3_ideas import box

from chb.figlib import FULL, figure

COLOURS = "real"
def rounds(p, n):
    x, out = settle(*FEED, HOT, p * ATM), []
    for _ in range(n):
        m = amounts(x, FEED)
        out.append(100 * m[2] / sum(m))
        x = settle(*FEED, HOT, p * ATM, k=K(HOT) / math.exp(lnphis(x, FEED, p * ATM, HOT)))
    return out


LOW, HIGH = rounds(100, 4), rounds(300, 4)
assert [round(v, 2) for v in LOW[:3]] == [16.18, 16.86, 16.87] and [round(v, 1) for v in HIGH[:3]] == [32.0, 35.3, 35.4]


@figure("p3-13-iterate", size=(FULL, 3.0), kind="graph",
        alt="On the left a circle of two boxes: the mixture gives the coefficients phi, and the coefficients give the next "
            "mixture. On the right the share of ammonia after each round. At 100 atmospheres it goes 16.18, 16.86, 16.87 and "
            "at 300 atmospheres 32.0, 35.3, 35.4.")
def iterate(c):
    page(c, FULL, 3.0)
    box(c, 2.5, 5.2, 3.6, 1.0, ["a guess of the mixture"], AMMO)
    box(c, 2.5, 2.2, 3.6, 1.0, ["the three $\\phi$, in it"], PLUM)
    c.arrow((1.5, 4.65), (1.5, 2.75), width=1.3)
    c.arrow((3.5, 2.75), (3.5, 4.65), width=1.3)
    lines(c, (3.65, 3.9), ("a better", "mixture"), pos="right", color="mutedtext", gap=2)
    words(c, (2.5, 6.9), "start: ideal gases", color="mutedtext")
    f = ph.Frame(c, (0, 3.2), (10, 40), box=(7.2, 1.05, 11.2, 6.7))
    f.axes("\\text{round}", "\\text{ammonia}", "", "percent", xticks=(0, 1, 2, 3), yticks=(10, 20, 30, 40))
    for row, colour, name in ((LOW, SKY, "100 atm"), (HIGH, ROSE, "300 atm")):
        c.path([f(k, v) for k, v in enumerate(row)], color=colour, width=1.2)
        for k, v in enumerate(row):
            dot(c, f(k, v), colour, r=0.11)
        words(c, f(3.2, row[-1]), name, pos="right", color=colour, gap=5)
    for k in range(3):
        words(c, f(k, LOW[k]), f"{LOW[k]:.2f}", pos="above" if k else "below right", color=SKY, gap=6)
        words(c, f(k, HIGH[k]), f"{HIGH[k]:.1f}", pos="below" if k else "below right", color=ROSE, gap=6)
