"""P1, Chapter 2, fig:mol-walk-of-errors. Five errors as five steps, each at a right angle to the way so far."""

import math

import numpy as np
from _p1_02 import EURO1, MARK

from chb.figlib import WIDE, figure

STEPS = (("volume", 2.1), ("current", 2.0), ("temperature", 1.1), ("pressure", 1.0), ("time", 0.3))      # percent, eq:mol-budget
ALL = math.sqrt(sum(s ** 2 for _, s in STEPS))
assert round(ALL, 1) == 3.3 and round(sum(s for _, s in STEPS), 1) == 6.5


@figure("p1-02-walk-of-errors", size=(WIDE, 2.7), kind="graph",
        alt="Above, five steps in a row on one line: 2.1, 2.0, 1.1, 1.0 and 0.3 percent, together 6.5. Below, the same steps, "
            "each at a right angle to the line from the start to the place reached so far. After the first the distance from "
            "the start is 2.1, then 2.9, 3.1, 3.3 and 3.3 percent.")
def walk_of_errors(c):
    x, top = 0.0, 4.35
    for name, s in STEPS:
        c.arrow((x, top), (x + s, top), color=EURO1, width=1.5)
        c.segment((x, top - 0.09), (x, top + 0.09), color=EURO1, width=0.8)
        c.text((x + s / 2, top), f"{s}", pos="above", gap=4, size="footnotesize")
        x += s
    c.text((x, top), "6.5", pos="right", gap=4, color=EURO1)
    start = np.array([1.7, 0.0])
    p = np.array([0.0, 0.0])
    for k, (name, s) in enumerate(STEPS):
        r = np.hypot(*p)
        u = np.array([1.0, 0.0]) if k == 0 else np.array([-p[1], p[0]]) / r
        q = p + s * u
        if k:
            c.segment(start, start + q, color="muted", width=0.7)
        c.arrow(start + p, start + q, color=EURO1, width=1.5)
        out = np.degrees(np.arctan2(*(p - q)[::-1])) + 90             # away from the start
        c.text(start + (p + q) / 2, f"{name} {s}", pos=float(out), gap=4, size="footnotesize")
        p = q
    assert round(np.hypot(*p), 1) == 3.3
    c.arrow(start, start + p, color=MARK, width=2.0)
    c.text(start + p / 2, "3.3", pos="left", gap=3, color=MARK)
