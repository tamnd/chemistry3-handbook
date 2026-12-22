"""F1, Chapter 5, fig:are-mean-life. Half-life and mean life of technetium-99m on one decay curve."""

import math

from _f1_05 import AREA, CURVE, GAP, LIFE, MEAN_LIFE, THIRD

from chb.figlib import WIDE, figure, tint
from chb.figlib import physics as ph


@figure("f1-05-mean-life", size=(WIDE, 2.8), kind="graph",
        alt="The part of the nuclei that is left against the time in hours, a falling curve from 100 percent. After 6.01 hours, the "
            "half-life, 50 percent are left. After 8.67 hours, the mean life, 37 percent are left. A rectangle from zero to 8.67 "
            "hours, 100 percent high, has the same area as the whole curve.")
def mean_life(c):
    f = ph.Frame(c, (0, 36), (0, 112), box=(0, 0, 11.6, 6.0))
    assert round(100 * math.exp(-1)) == 37
    ts = [0.3 * i for i in range(121)]
    ys = [100 * 0.5 ** (t / LIFE) for t in ts]
    c.polygon([f(0, 0), *(f(t, y) for t, y in zip(ts, ys, strict=True)), f(36, 0)], fill=tint(AREA, 0.7), color="none", width=0)
    f.axes("", "", "", "", xticks=(0, 6, 12, 18, 24, 30, 36), yticks=(0, 50, 100), over=0.3)
    c.path([f(0, 100), f(MEAN_LIFE, 100), f(MEAN_LIFE, 0)], color=GAP, width=1.3)
    c.curve([f(t, y) for t, y in zip(ts, ys, strict=True)], color=CURVE, width=1.7)
    c.segment(f(0, 50), f(LIFE, 50), color=THIRD, width=1.0, dash="dashed")
    c.segment(f(LIFE, 50), f(LIFE, 0), color=THIRD, width=1.0, dash="dashed")
    c.point(f(LIFE, 50), color=THIRD, r=2.6)
    c.point(f(MEAN_LIFE, 100 * math.exp(-1)), color=GAP, r=2.6)
    c.text(f(9.6, 88), "mean life 8.67 h", pos="right", color=GAP, gap=0)
    c.text(f(9.6, 73), r"37\,\% left", pos="right", color=GAP, gap=0)
    c.text(f(LIFE - 0.4, 14), "6.01 h", pos="left", color=THIRD, gap=0)
    c.text((0.1, 6.6), r"nuclei left (\%)", pos="right", gap=0)
    c.text((11.6, -1.25), "time (h)", pos="left", gap=0)
