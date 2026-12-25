"""F7, Chapter 12, fig:brk-opening. A pencil on its tip, the same pencil on its way down, and the ring of all places where it can lie."""

import math

import numpy as np
from _f7_12 import DARK, GREY, WRONG, page, polar

from chb.figlib import FULL, figure


def pencil(c, tip, deg, long, wide=0.34, full=True):
    """A pencil with its tip at a point of the page, that points away in the direction deg."""
    t, u = np.array(polar(1, deg)), np.array(polar(1, deg + 90))
    tip = np.asarray(tip, float)

    def q(a, b):
        return tuple(tip + a * t + b * wide / 2 * u)
    cone, line, w = min(0.6, 0.3 * long), DARK if full else GREY, 1.0
    body, wood, lead = ("#FBBF24", "#F5DEB3", DARK) if full else ("#F8FAFC", "#F8FAFC", "#CBD5E1")
    c.path([q(cone, 1), q(long, 1), q(long, -1), q(cone, -1)], closed=True, fill=body, color=line, width=w)
    c.path([q(0, 0), q(cone, 1), q(cone, -1)], closed=True, fill=wood, color=line, width=w)
    c.path([q(0, 0), q(0.3 * cone, 0.3), q(0.3 * cone, -0.3)], closed=True, fill=lead, color=line, width=w)
    if full:
        for b in (0.33, -0.33):
            c.segment(q(cone, b), q(long, b), color="#B45309", width=0.7)
        c.path([q(long, 1), q(long + 0.2, 1), q(long + 0.2, -1), q(long, -1)], closed=True, fill="#F9A8D4", color=line, width=w)


@figure("f7-12-opening-pencil-on-its-tip", size=(FULL, 2.6), kind="drawing",
        alt="Three pictures. Left, a pencil stands upright on its tip on a table. Middle, the same pencil leans to the right, and a bent arrow shows that it falls. Right, the table seen from the side and from above: a pencil lies with its tip at the middle and points to one place of a ring, and pale pencils show some of the other places.")
def fall(c):
    page(c, FULL, 2.6)
    for x in (2.0, 6.0):
        c.path([(x + 1.55 * math.cos(a), 1.3 + 0.42 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 60)], closed=True, fill="#EEF2F7", color=GREY, width=0.9)
    pencil(c, (2.0, 1.3), 90, 3.7)
    pencil(c, (5.6, 1.3), 58, 3.7)
    c.segment((5.6, 1.3), (5.6, 5.3), color=GREY, width=0.9, dash="dashed")
    arc = [polar(4.25, a, (5.6, 1.3)) for a in np.linspace(88, 66, 20)]
    c.path(arc[:-1], color=WRONG, width=1.6)
    c.arrow(arc[-3], arc[-1], color=WRONG, width=1.6)
    mid, a, b = (10.85, 3.1), 2.3, 1.25
    c.path([(mid[0] + a * math.cos(t), mid[1] + b * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 90)], closed=True, fill="#EEF2F7", color=WRONG, width=1.6)
    for k in [*range(1, 8), 0]:
        t = math.radians(-32 + 45 * k)
        x, y = 0.93 * a * math.cos(t), 0.93 * b * math.sin(t)
        pencil(c, mid, math.degrees(math.atan2(y, x)), math.hypot(x, y) - (0 if k else 0.2), 0.3 if k == 0 else 0.22, full=k == 0)
    for x, word in ((2.0, "all sides are equal"), (6.2, "it falls"), (10.85, "one place in a ring")):
        c.text((x, 0.35), word, size="small", tick=True)
