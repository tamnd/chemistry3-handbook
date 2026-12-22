"""F2, Chapter 7, fig:cry-fold-the-paper. A circle of paper becomes a cone in two folds, and a fluted paper in many."""

import math

from _f2_07 import PAPER, PUSH, tint

from chb.figlib import FULL, figure

R = 1.0
RIM, HIGH = R / 2, R * math.sqrt(3) / 2                      # the cone: half of the rim, the same side
assert abs(2 * math.degrees(math.asin(RIM / R)) - 60) < 1e-9


def wedge(c, a0, a1, fill=0.8, **kw):
    n = 40
    c.path([(0, 0), *[(R * math.cos(math.radians(a0 + (a1 - a0) * i / n)), R * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]], closed=True,
           fill=tint(PAPER, fill), width=1.0, **kw)


@figure("f2-07-fold-the-paper", size=(FULL, 1.75), panels=5, cols=5, kind="drawing",
        alt="Five drawings. A: a flat circle of paper with a dashed line through its middle. B: the half circle, with a dashed line. C: the quarter circle. "
            "D: a cone, with three layers at the left and one at the right, open by 60 degrees. E: a paper with many folds, a fan that stands on its tip.")
def fold(a, b, c, d, e):
    for k in (a, b, c, d, e):
        k.view(-1.12, 1.12, -1.1, 1.2)
    a.circle((0, 0), R, fill=tint(PAPER, 0.8), width=1.0)
    a.segment((-R, 0), (R, 0), dash="dashed", color=PUSH, width=1.0)
    a.caption = "flat"
    wedge(b, 0, 180)
    b.segment((0, 0), (0, R), dash="dashed", color=PUSH, width=1.0)
    b.caption = "half"
    wedge(c, 90, 180, 0.6)
    c.caption = "quarter"
    base = -0.55
    rim = [(RIM * math.cos(math.radians(t)), base + HIGH + 0.16 * math.sin(math.radians(t))) for t in range(0, 361, 6)]
    d.path([(0, base), *[p for p in rim[30:]]], closed=True, fill=tint(PAPER, 0.75), width=1.0)
    d.path(rim, closed=True, fill=tint(PAPER, 0.9), width=1.0)
    for k in (1, 2):
        d.path([(-RIM + 0.07 * k, base + HIGH - 0.03 - 0.045 * k), (0.02 * k, base + 0.05 * k)], width=0.8)
    d.text((-0.62, 0.72), "3", gap=0, color=PUSH)
    d.text((0.62, 0.72), "1", gap=0, color=PUSH)
    d.caption = "cone"
    n, pts = 8, []
    for i in range(2 * n + 1):
        t = math.radians(-30 + 60 * i / (2 * n))
        pts.append((R * math.sin(t), base + R * math.cos(t) - (0.09 if i % 2 else 0)))
    for i in range(2 * n):
        e.path([(0, base), pts[i], pts[i + 1]], closed=True, fill=tint(PAPER, 0.82 if i % 2 else 0.5), width=0.7)
    e.caption = "fluted"
