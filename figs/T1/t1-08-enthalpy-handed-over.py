"""T1, Chapter 8, Section 4. Temperatures along the wall for two equal streams: same direction, and against each other."""

import math

from _t1 import page, words
from _t1_08 import COLD, GREY, HOT, plot

from chb.figlib import FULL, figure

H = 2.7
HI, LO = 72, 4
MIDDLE = (HI + LO) / 2
SHARE = 0.9
assert MIDDLE == 38 and f"{LO + SHARE * (HI - LO):.1f}" == "65.2" and f"{HI - SHARE * (HI - LO):.1f}" == "10.8"


@figure("t1-08-enthalpy-handed-over", size=(FULL, H), kind="graph",
        alt="Two graphs of temperature along the wall. Left both streams run to the right: the hot one falls from 72 and the cold one rises from 4 degrees Celsius, and they meet at 38 degrees. Right they run against each other: the hot one falls from 72 to 10.8 degrees to the right, and the cold one comes from the right with 4 degrees and leaves on the left with 65.2 degrees. The two lines are parallel.")
def way(c):
    page(c, FULL, H)
    for k, name in enumerate(("in the same direction", "against each other")):
        x0 = 1.15 + 6.75 * k
        at = plot(c, (x0, 1.05, x0 + 4.7, 5.3), (0, 1), (0, 80), (), (0, 20, 40, 60, 80), "along the wall", "Temperature, °C" if k == 0 else "", drop=0.45)
        words(c, x0 + 2.35, 6.35, name)
        n = 40
        if k == 0:
            f = [MIDDLE + (HI - MIDDLE) * math.exp(-5 * i / n) for i in range(n + 1)]
            g = [MIDDLE - (MIDDLE - LO) * math.exp(-5 * i / n) for i in range(n + 1)]
            c.segment(at(0, MIDDLE), at(1, MIDDLE), color=GREY, width=0.8, dash="dashed")
            words(c, at(0.62, 0)[0], at(0, MIDDLE)[1] + 0.75, "38 °C at best", colour="mutedtext")
        else:
            f = [HI - SHARE * (HI - LO) * i / n for i in range(n + 1)]
            g = [LO + SHARE * (HI - LO) * (1 - i / n) for i in range(n + 1)]
        for h, colour, back in ((f, HOT, False), (g, COLD, k == 1)):
            pts = [at(i / n, h[i]) for i in range(n + 1)]
            c.path(pts, color=colour, width=1.8)
            i = 10 if k == 0 else 20
            p, q = (pts[i], pts[i + 1]) if not back else (pts[i + 1], pts[i])
            c.path([p, q], color=colour, width=1.8, arrow="->")
        if k == 0:
            words(c, *at(0.06, 74), "hot, from 72 °C", pos="right", colour=HOT)
            words(c, *at(0.2, 7), "cold, from 4 °C", pos="right", colour=COLD)
        else:
            words(c, *at(0.36, 63), "hot, from 72 °C", pos="right", colour=HOT)
            words(c, *at(0.60, 9), "cold, from 4 °C", pos="left", colour=COLD)
            words(c, *at(1.02, 14.5), "10.8 °C", pos="right", colour=HOT)
            words(c, at(0, 0)[0] + 0.7, at(0, 44)[1], "65.2 °C", colour=COLD)
