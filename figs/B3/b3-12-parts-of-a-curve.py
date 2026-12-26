"""B3, Chapter 12, fig:pcr-parts. Glass D3 of data/B3/real-curves (Boggy and Woolf 2010, CC BY): the light on a plain scale, and the light above the ground on a log scale."""

import math

from _b3 import GREY, WRONG, page, tint
from _b3_01 import plot, words
from _b3_12 import CURVES, GLASSES, above
from chb.figlib import FULL, figure

INK = "#15803D"


@figure("b3-12-parts-of-a-curve", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Two graphs of the same glass against the cycle. On the left the light stays at 0.2 for twenty cycles, climbs and bends over near 1. On the right, on a log scale, the light above the ground is noise at first, then a straight line from cycle 21 to 28, then flat. A red line at 0.1 is crossed at cycle 26.4.")
def parts(c):
    page(c, FULL, 2.8)
    at = plot(c, 1.15, 1.2, 5.2, 4.9, (0, 40), (0, 1.1), [0, 10, 20, 30, 40], [0, 0.2, 0.4, 0.6, 0.8, 1], "cycle", "light")
    for a, b, t, v in ((1, 21, "ground", 0.33), (21, 29, "climb", 0.72), (32, 40, "flat end", 1.03)):
        words(c, at((a + b) / 2 if t != "climb" else 22, 0)[0], at(0, v)[1], t, colour="mutedtext")
    for k, v in enumerate(CURVES["D3"]):
        c.circle(at(k + 1, v), 0.075, fill=INK, color=INK)
    at = plot(c, 8.1, 1.2, 5.2, 4.9, (0, 40), (-3, 0.2), [0, 10, 20, 30, 40], [-3, -2, -1, 0], "cycle", "light above the ground", ywords=["0.001", "0.01", "0.1", "1"])
    c.polygon([at(20.5, -3), at(28, -3), at(28, 0.2), at(20.5, 0.2)], fill=tint(INK, 0.9), color=None)
    up = above("D3")
    for k, v in enumerate(up):
        if v > 1e-3:
            real = k + 1 >= 19
            c.circle(at(k + 1, math.log10(v)), 0.075, fill=INK if real else "white", color=INK if real else GREY, width=0.8)
    c.segment(at(0, -1), at(40, -1), color=WRONG, width=1.2)
    words(c, at(1, 0)[0], at(0, -0.85)[1], "the line", "right", WRONG)
    cross_at = GLASSES["D3"][1]
    c.segment(at(cross_at, -3), at(cross_at, -1), color=WRONG, width=0.9, dash="dashed")
    words(c, at(27.4, 0)[0], at(0, -2.6)[1], f"cycle {cross_at:.1f}", "right", WRONG)
    words(c, at(8, 0)[0], at(0, -1.6)[1], "noise", colour="mutedtext")
