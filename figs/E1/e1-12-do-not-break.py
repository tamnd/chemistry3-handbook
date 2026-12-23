"""E1, Chapter 12, fig:pil-do-not-break. A slow tablet swallowed whole, and the same one after it was crushed: one amount, two curves."""

import numpy as np
from _e1 import page
from _e1_12 import ACTIVE, BAND, one_tablet, tint

from chb.figlib import BACK, WIDE, figure
from chb.figlib import physics as ph

XS = np.linspace(0, 24, 400)
WHOLE, CRUSHED = [one_tablet(x, enter=0.12) for x in XS], [one_tablet(x) for x in XS]
LOW, HIGH = 0.12, 0.45
assert LOW < max(WHOLE) < HIGH < 0.7 < max(CRUSHED)


@figure("e1-12-do-not-break", size=(WIDE, 2.4), kind="graph",
        alt="Two curves against time, and a green band with the words: it helps. The whole tablet gives a low, wide curve that stays inside the band for many hours. The crushed one gives a high "
            "top far above the band, where the harm grows, and then falls below it earlier.")
def broken(c):
    page(c, WIDE, 2.4)
    w = WIDE * 2.54
    f = ph.Frame(c, (0, 24), (0, 0.8), box=(0.5, 0.9, w - 2.3, 5.1))
    c.path([f(0, LOW), f(24, LOW), f(24, HIGH), f(0, HIGH)], closed=True, color=None, fill=tint(BAND, 0.8), layer=BACK)
    f.axes("", "", "", "", xticks=(), yticks=(), over=(0.2, 0.15))
    c.path(f.pts(XS, CRUSHED), color=ACTIVE, width=1.8)
    c.path(f.pts(XS, WHOLE), color="#0F6868", width=1.8)
    c.text(f(4.1, 0.66), "crushed: all of it at once", pos="right", gap=0, color=ACTIVE, halo=True)
    c.text(f(10.5, 0.375), "whole: over many hours", pos="right", gap=0, color="#0F6868")
    for y, t in ((0.62, "more harm"), (0.285, "it helps"), (0.05, "too little")):
        c.text(f(24, y) + (0.35, 0), t, pos="right", gap=0, color=BAND if t == "it helps" else "ink")
    c.text((0.7, 5.65), "amount in the blood", pos="right", gap=0)
    c.text((w - 2.1, 0.35), "time", pos="left", gap=0)
