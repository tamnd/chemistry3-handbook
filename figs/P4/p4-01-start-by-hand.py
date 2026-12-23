"""P4, Chapter 1, fig:rat-start-by-hand. The still picture of interactive/start-by-hand: a chord from 0 to 5 minutes."""

import math

from _p4_01 import FORWARD, FULL, HIDDEN, USED, frame, page, tint

from chb.figlib import figure

K, C0, T = 0.1, 80.0, 5.0                              # 1/min, mmol/L, min; invented decay
p = lambda t: C0 * math.exp(-K * t)                    # noqa: E731
CHORD, START, MID = (C0 - p(T)) / T, K * C0, K * (C0 + p(T)) / 2
assert (round(CHORD, 1), round(START, 1), round(MID, 1)) == (6.3, 8.0, 6.4)


@figure("p4-01-start-by-hand", size=(FULL, 2.4), kind="graph",
        alt="Left, a concentration that falls from 80 mmol/L, with a chord from the start to minute 5 and the tangent at the start as a "
            "dashed line. Right, three bars in mmol/(L min): the chord 6.3, the true slope at the start 8.0, the true slope in the middle "
            "of the chord 6.4.")
def chord(c):
    page(c, FULL, 2.4)
    f = frame(c, (0, 20), (0, 80), (1.05, 0.85, 7.0, 5.4))
    f.axes("t", "c", "min", "mmol/L", xticks=range(0, 21, 5), yticks=range(0, 81, 20), over=0.3)
    c.segment(f(0, C0), f(10, 0), color=FORWARD, width=0.9, dash="dashed")
    f.curve(p, 0, 20, color=USED)
    c.segment(f(0, C0), f(T, p(T)), color=HIDDEN, width=1.5)
    f.point(0, C0, color=HIDDEN, r=2.8)
    f.point(T, p(T), color=HIDDEN, r=2.8)
    x0, k = 10.0, 0.3
    c.text((x0 - 1.7, 5.2), "slope in mmol/(L min)", pos="right", gap=0)
    for y, v, w, colour in ((3.95, CHORD, "chord", HIDDEN), (2.75, START, "start", FORWARD), (1.55, MID, "middle", USED)):
        c.path([(x0, y - 0.24), (x0 + k * v, y - 0.24), (x0 + k * v, y + 0.24), (x0, y + 0.24)], closed=True, width=0.7, color=colour,
               fill=tint(colour, 0.6))
        c.text((x0, y), w, pos="left", gap=6)
        c.label((x0 + k * v, y), f"{v:.1f}", pos="right", gap=5)
    c.segment((x0, 1.0), (x0, 4.5), width=0.7)
