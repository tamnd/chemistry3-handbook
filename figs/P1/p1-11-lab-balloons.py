"""P1, Chapter 11, fig:sha-lab-balloons. The home lab: a pair, two pairs twisted together, and the two lengths to measure."""

import numpy as np
from _p1_11 import balloons

from chb.figlib import FULL, domains, figure, models

TETRA = np.asarray(domains.directions(4)[0], float)
LENGTH = 1.75                                               # from the knot to the tip, as in the helper


def tip(direction, view):
    return np.asarray(models._place(LENGTH * np.asarray(direction, float), **view)[0])


@figure("p1-11-lab-balloons", size=(FULL, 2.5), panels=3, share=False, ratios=(1.15, 1, 1.15), kind="drawing",
        alt="Three steps with balloons. (a) Two balloons are tied neck to neck and lie in one line. (b) Four balloons, two pairs "
            "that are twisted at the necks, point to the corners of a tetrahedron. (c) The same four from another "
            "side, with a line from the knot to a tip, the length L, and a dashed line from this tip to another tip, the distance t.")
def lab_balloons(a, b, c):
    balloons(a, [(1, 0, 0), (-1, 0, 0)], turn=0, tilt=0, scale=0.9)
    a.caption = "one pair"
    balloons(b, TETRA, turn=28, tilt=10, scale=0.95)
    b.caption = "two pairs"
    # The same bunch, turned so that two of the balloons lie in the plane of the page.
    up, side = np.sqrt(1 / 3), np.sqrt(2 / 3)
    bunch = [(side, up, 0), (-side, up, 0), (0, -up, side), (0, -up, -side)]
    assert all(abs(np.dot(p, q) + 1 / 3) < 1e-9 for k, p in enumerate(bunch) for q in bunch[:k])
    view = {"turn": 14, "tilt": 0, "at": (0.0, 0.0), "scale": 0.95}
    balloons(c, bunch, turn=14, tilt=0, scale=0.95)
    q, p = sorted((tip(d, view) for d in bunch[:2]), key=lambda r: r[0])
    c.segment((0, 0), p, color="ink", width=1.6)
    c.segment(q, p, color="ink", width=1.6, dash="dashed")
    c.point((0, 0), r=2.4, color="ink")
    c.label(0.6 * p, "L", pos="below right", gap=2)
    c.label(0.5 * (p + q), "t", pos="above", gap=4)
    c.caption = "what you measure"
