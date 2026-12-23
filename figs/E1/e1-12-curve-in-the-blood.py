"""E1, Chapter 12, fig:pil-curve. The amount in the blood after one tablet, for a substance with no name: k(in) = 1.2/h, half-life 4 h."""

import numpy as np
from _e1 import page
from _e1_12 import ACTIVE, BAND, one_tablet, tint, top_of

from chb.figlib import BACK, WIDE, figure
from chb.figlib import physics as ph

T, TOP = top_of(), one_tablet(top_of())
assert abs(T - 1.885) < 0.01 and round(100 * TOP) == 72
RATIO = one_tablet(12) / one_tablet(8)
assert abs(RATIO - 0.5) < 0.005


@figure("e1-12-curve-in-the-blood", size=(WIDE, 2.7), kind="graph",
        alt="A curve of the amount in the blood against the time from 0 to 24 hours. It climbs to a top after about two hours and falls slowly. Left of the top the ground is tinted: more "
            "comes in. Two dots at 8 and at 12 hours show that the amount halves in four hours.")
def curve(c):
    page(c, WIDE, 2.7)
    w = WIDE * 2.54
    f = ph.Frame(c, (0, 24), (0, 0.8), box=(0.6, 1.05, w - 0.5, 5.6))
    c.path([f(0, 0), f(T, 0), f(T, 0.8), f(0, 0.8)], closed=True, color=None, fill=tint(BAND, 0.82), layer=BACK)
    f.axes("", "", "", "", xticks=range(0, 25, 4), yticks=(), over=(0.2, 0.15))
    xs = np.concatenate([np.linspace(0, 4, 90), np.linspace(4.1, 24, 100)])
    c.path(f.pts(xs, [one_tablet(x) for x in xs]), color=ACTIVE, width=1.8)
    c.point(f(T, TOP), color=ACTIVE, r=2.6)
    c.text(f(T, TOP), "top: as much leaves as comes in", pos="right", gap=8, halo=True)
    c.text(f(2.2, 0.12), "more comes in", pos="right", halo=True, gap=0)
    c.arrow(f(2.15, 0.12), f(1.0, 0.12), color=BAND, width=1.0)
    c.text(f(13.6, 0.39), "more goes out than comes in", pos="center", halo=True)
    a, b = one_tablet(8), one_tablet(12)
    for x, y in ((8, a), (12, b)):
        c.point(f(x, y), color="ink", r=2.4)
        c.path([f(x, 0), f(x, y)], color="muted", width=0.7, dash="dashed")
    c.path([f(8, a), f(12, a)], color="muted", width=0.7, dash="dashed")
    c.arrow(f(12, a), f(12, b), color="ink", width=1.0)
    c.text(f(12.2, (a + b) / 2 + 0.01), "half", pos="right", gap=3, halo=True)
    c.text(f(10, 0.06), "4 hours", pos="center", halo=True)
    c.text((w - 0.3, 0.32), "hours after the tablet", pos="left", gap=0)
    c.text((0.8, 6.1), "amount in the blood", pos="right", gap=0)
