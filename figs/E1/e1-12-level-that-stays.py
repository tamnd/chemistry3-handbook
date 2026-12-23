"""E1, Chapter 12, fig:pil-level. A level that swings inside a band, with no numbers."""

import numpy as np
from _e1 import page
from _e1_12 import ACTIVE, BAND, one_tablet, tint

from chb.figlib import BACK, WIDE, figure
from chb.figlib import physics as ph

STEP, N = 6.0, 9


def level(t):
    return sum(one_tablet(t - STEP * k, half=6.0, enter=1.0) for k in range(N))


@figure("e1-12-level-that-stays", size=(WIDE, 2.2), kind="graph",
        alt="A curve with waves climbs during the first three tablets into a green band and then swings inside it. Above the band stands: more harm. In it: it helps. Below it: too little. "
            "The axes have no numbers.")
def stays(c):
    page(c, WIDE, 2.2)
    w = WIDE * 2.54
    f = ph.Frame(c, (0, STEP * N), (0, 2.4), box=(0.5, 0.85, w - 2.6, 4.6))
    c.path([f(0, 0.95), f(STEP * N, 0.95), f(STEP * N, 1.85), f(0, 1.85)], closed=True, color=None, fill=tint(BAND, 0.8), layer=BACK)
    f.axes("", "", "", "", xticks=(), yticks=(), over=(0.2, 0.15))
    xs = np.linspace(0, STEP * N, 700)
    ys = [level(x) for x in xs]
    late = [y for x, y in zip(xs, ys, strict=True) if x > 4 * STEP]
    assert 0.95 < min(late) and max(late) < 1.85
    c.path(f.pts(xs, ys), color=ACTIVE, width=1.6)
    for k in range(N):
        c.arrow(f(STEP * k, 0) - (0, 0.42), f(STEP * k, 0) - (0, 0.04), color="ink", width=0.8)
    c.text((0.5, 0.15), "each arrow is one tablet", pos="right", gap=0, color="mutedtext")
    for y, t in ((2.15, "more harm"), (1.4, "it helps"), (0.45, "too little")):
        c.text(f(STEP * N, y) + (0.35, 0), t, pos="right", gap=0, color=BAND if t == "it helps" else "ink")
    c.text((0.7, 5.15), "amount in the blood", pos="right", gap=0)
    c.text((w - 2.4, 0.15), "time", pos="left", gap=0)
