"""O1, Chapter 7, fig:hil-two-sticks. The light of two sticks with the same filling against the time. The brightness is k times what is left,
so the area under each curve is the same."""

import math

import numpy as np

from _o1_07 import COLD, WARM, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

SLOW, FAST = 0.10, 0.80                     # 1/h, chosen for the drawing: a ratio of 8


def light(k, t):
    """The brightness of a stick at the time t, as a share of the whole light in an hour."""
    return k * math.exp(-k * t)


for _k in (SLOW, FAST):
    _t = np.linspace(0, 400, 400001)
    _y = _k * np.exp(-_k * _t)
    assert abs(float(((_y[1:] + _y[:-1]) / 2 * np.diff(_t)).sum()) - 1) < 1e-4
assert light(SLOW, 12) > 100 * light(FAST, 12)


@figure("o1-07-two-sticks", size=(FULL, 2.4), kind="graph",
        alt="Two curves of brightness against time over 24 hours. The warm stick starts eight times as bright and is dark after about six hours. The cold stick "
            "starts dim and still glows after a night. The two shaded areas are equal.")
def sticks(c):
    page(c, FULL, 2.4)
    f = ph.Frame(c, (0, 24), (0, 0.85), box=(1.0, 1.0, 12.4, 5.5))
    for k, ink, shade in ((FAST, WARM, 0.75), (SLOW, COLD, 0.72)):
        pts = [tuple(f(t, light(k, t))) for t in np.linspace(0, 24, 241)]
        c.region([tuple(f(0, 0)), *pts, tuple(f(24, 0))], color=ink, k=shade)
        c.path(pts, color=ink, width=1.6)
    c.segment(f(0, 0), f(24.3, 0), color="ink", width=0.6)
    c.segment(f(0, 0), f(0, 0.85), color="ink", width=0.6)
    for t in range(0, 25, 6):
        c.label(f(t, 0), str(t), pos="below", gap=3, size="footnotesize", tick=True)
    c.text((6.7, 0.2), "hours after the start", pos="center")
    c.text((1.15, 5.75), "brightness", pos="right", gap=0)
    c.text(f(1.3, 0.42), "in warm water", pos="right", gap=0, color=WARM)
    c.text(f(9.0, light(SLOW, 9.0)), "in ice water", pos="above right", gap=3, color=COLD)
