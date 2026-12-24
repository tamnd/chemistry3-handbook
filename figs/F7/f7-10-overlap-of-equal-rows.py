"""F7, Chapter 10, fig:cmb-round-the-p. The overlap of a ball that goes round a p cloud."""

import math

import numpy as np
from _f7_10 import FLAT, MIRROR, TURN, around, atom, p_cloud, page, paint, s_cloud

from chb.figlib import FULL, figure


@figure("f7-10-overlap-of-equal-rows", size=(FULL, 2.25), kind="graph",
        alt="At the left a lying p cloud and a ball at three places of a circle: on the axis, at 60 degrees and at 90 degrees. At the right the overlap over the angle, a cosine from 1 at 0 degrees through 0 at 90 degrees to minus 1 at 180 degrees. Three dots mark 1, one half and 0.")
def going(c):
    page(c, FULL, 2.25)
    at, s = (2.7, 2.85), 1.08
    v = (*FLAT, s, at)
    c.circle(at, 1.95 * s, color="light", width=0.9, dash="dashed")
    c.segment((at[0], 0.4), (at[0], 5.6), color=MIRROR, width=1.0, dash="dashed")
    parts = [*p_cloud(c, v, (0, 0, 0), (0, 1, 0), 1.35), *atom(c, v, (0, 0, 0), lift=9)]
    for t, o in ((0, 0.88), (60, 0.6), (90, 0.6)):
        a = math.radians(t)
        parts += s_cloud(c, v, (0, 1.95 * math.cos(a), 1.95 * math.sin(a)), 0.55, 1, opacity=o)
    paint(parts)
    around(c, at, 1.35, 32, 28, kind=TURN)
    x0, x1, y0 = 7.2, 12.9, 2.85
    def spot(t):
        return x0 + t / 180 * (x1 - x0), y0 + 1.75 * math.cos(math.radians(t))
    c.segment((x0, y0 - 1.95), (x0, y0 + 2.1), width=1.0)
    c.segment((x0, y0), (x1 + 0.2, y0), width=1.0)
    c.path([spot(t) for t in np.linspace(0, 180, 90)], color=TURN, width=1.8)
    for t in (0, 60, 90):
        c.circle(spot(t), 0.09, fill=TURN, color="white", width=0.6)
    for value in (1, 0.5, 0, -1):
        y = y0 + 1.75 * value
        c.segment((x0 - 0.1, y), (x0, y), width=0.9)
        c.label((x0 - 0.18, y), f"{value:g}", pos="left", gap=0, size="small")
    for t in (60, 90, 180):
        c.segment((spot(t)[0], y0), (spot(t)[0], y0 - 0.1), width=0.9)
        c.label((spot(t)[0] + (-0.3 if t == 90 else 0), y0 - 0.33 if t < 180 else y0 + 0.32), rf"{t}^\circ", pos="center", size="small")
    c.segment((x0, spot(60)[1]), spot(60), color="muted", width=0.8, dash="dashed")
    c.segment((spot(60)[0], y0), spot(60), color="muted", width=0.8, dash="dashed")
    c.label((x0 + 0.15, y0 + 2.1), r"S/S_0", pos="right", gap=0)
