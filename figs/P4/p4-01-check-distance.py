"""P4, Chapter 1, fig:rat-check-distance. One invented record three times, with three pairs of points for the slope at the arrow."""

import math
import random

from _p4_01 import FULL, HIDDEN, USED, frame, page

from chb.figlib import figure

rnd = random.Random(4)
TS = list(range(0, 41, 2))
YS = [math.exp(-t / 12) + rnd.gauss(0, 0.012) for t in TS]
I = 7                                                  # the point at 14
YS[I - 1], YS[I + 1] = YS[I - 1] - 0.035, YS[I + 1] + 0.03
TRUE = -math.exp(-14 / 12) / 12


@figure("p4-01-check-distance", size=(FULL, 1.95), kind="graph",
        alt="Three times the same points that fall on a bent curve, with an arrow at one time. A: a line through the two nearest "
            "points, much too flat. B: a line through two points at a middle distance, which touches the curve. C: a line through two "
            "points far away, one at the top of the curve and one far down, which cuts across the bend.")
def distances(c):
    page(c, FULL, 1.95)
    for j, (name, h) in enumerate((("A", 1), ("B", 3), ("C", 7))):
        x0 = 0.5 + 4.55 * j
        f = frame(c, (0, 40), (0, 1.05), (x0, 0.55, x0 + 3.55, 4.0))
        f.axes("t", "S", xticks=(), yticks=(), over=0.22, grid=False)
        for t, y in zip(TS, YS, strict=True):
            c.point(f(t, y), color=USED, hollow=True, r=1.4)
        a, b = I - h, I + h
        s = (YS[b] - YS[a]) / (TS[b] - TS[a])
        mid = (YS[a] + YS[b]) / 2
        w = max(10, 2 * h + 1)
        w = min(w, 14)
        c.segment(f(14 - w, mid - w * s), f(14 + w, mid + w * s), color=HIDDEN, width=1.1)
        for i in (a, b):
            c.point(f(TS[i], YS[i]), color=HIDDEN, r=2.4)
        c.arrow(f(14, 0.62 if j < 2 else 0.86), f(14, 0.43 if j < 2 else 0.62), width=1.0)
        c.text((x0 + 1.9, 4.55), name, pos="center")
