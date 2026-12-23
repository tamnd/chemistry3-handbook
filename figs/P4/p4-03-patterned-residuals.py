"""P4, Chapter 3, fig:hon-patterned-residuals. Four invented sets of residuals with one size of scatter."""

import random

from _p4_03 import BACK, FORMED, FORWARD, FULL, HIDDEN, frame, left_over, np, page

from chb.figlib import figure

T = np.arange(1, 21)
_rng = random.Random(11)
NOISE = np.array([_rng.gauss(0, 0.45) for _ in T])
NOISE -= NOISE.mean()
SETS = (("noise", NOISE, FORWARD), ("a bow", 0.6 * NOISE + 1.6 * (((T - 10.5) / 9.5) ** 2 - 0.37), HIDDEN),
        ("a step", 0.6 * NOISE + np.where(T < 11.5, -0.85, 1.0), FORMED), ("a trend at the end", 0.7 * NOISE - 0.02 * np.maximum(0, T - 11) ** 2, BACK))


@figure("p4-03-patterned-residuals", size=(FULL, 2.6), kind="graph",
        alt="Four plots of twenty rings around a line of zero. Noise: rings on both sides without order. A bow: above the line, then below, then above. "
            "A step: all below in the first half, all above in the second. A trend at the end: noise first, and then the rings go down and down.")
def patterns(c):
    page(c, FULL, 2.6)
    for i, (name, r, colour) in enumerate(SETS):
        x, y = 0.35 + 6.75 * (i % 2), 3.65 - 3.3 * (i // 2)
        f = frame(c, (0, 21), (-2.3, 2.3), (x, y, x + 6.0, y + 2.2))
        c.segment(f(0, -2.3), f(0, 2.3), width=0.7)
        left_over(c, f, T, r, color=colour, hollow=True, r=1.6)
        c.text((x + 0.1, y + 2.55), name, pos="right", gap=0, color=colour)
    c.label((13.3, 0.35 + 0.75), "t", pos="center")
