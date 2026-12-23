"""P4, Chapter 1, fig:rat-choose-the-distance. The still picture of interactive/choose-the-distance: k h = 0.25 and 0.5 percent."""

import math

from _p4_01 import FORWARD, FULL, HIDDEN, USED, frame, page, tint

from chb.figlib import figure

K, T, H, A = 0.1, 10.0, 2.5, 0.005                     # 1/min, min, min, part; invented decay
p = lambda t: 100 * math.exp(-K * t)                   # noqa: E731
JUMPS, BEND = 100 * A / (math.sqrt(2) * K * H), 100 * (K * H) ** 2 / 6
assert round(JUMPS, 1) == 1.4 and round(BEND, 1) == 1.0


@figure("p4-01-choose-the-distance", size=(FULL, 2.4), kind="graph",
        alt="Left, a curve that falls and the line through two of its points, 2.5 minutes before and after minute 10. Right, two bars "
            "for the error of the slope: 1.4 percent from the jumps, 1.0 percent from the bend, and a third for both, 1.8 percent.")
def choose(c):
    page(c, FULL, 2.4)
    f = frame(c, (0, 20), (0, 100), (1.05, 0.85, 7.0, 5.4))
    f.axes("t", "S", "min", "", xticks=range(0, 21, 5), yticks=(0, 50, 100), over=0.3)
    f.curve(p, 0, 20, color=USED)
    a, b = T - H, T + H
    s = (p(b) - p(a)) / (2 * H)
    mid = (p(a) + p(b)) / 2
    c.segment(f(3, mid - 7 * s), f(17, mid + 7 * s), color=HIDDEN, width=1.1)
    for t in (a, b):
        f.point(t, p(t), color=HIDDEN, r=2.6)
        c.helper(f(t, 0), f(t, p(t)))
    c.dimension(f(a, 8), f(b, 8), "2h") if hasattr(c, "dimension") else c.label(f(T, 8), "2h", pos="center")
    x0, k = 10.3, 0.85
    c.text((x0 - 1.6, 5.2), "error of the slope", pos="right", gap=0)
    for y, v, w, colour in ((3.95, JUMPS, "jumps", HIDDEN), (2.75, BEND, "bend", FORWARD), (1.55, math.hypot(JUMPS, BEND), "both", "ink")):
        c.path([(x0, y - 0.24), (x0 + k * v, y - 0.24), (x0 + k * v, y + 0.24), (x0, y + 0.24)], closed=True, width=0.7, color=colour,
               fill=tint(colour, 0.6))
        c.text((x0, y), w, pos="left", gap=6)
        c.label((x0 + k * v, y), f"{v:.1f}\\,\\%", pos="right", gap=5)
    c.segment((x0, 1.0), (x0, 4.5), width=0.7)
