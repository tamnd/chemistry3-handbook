"""A centre with four groups, drawn by hand for the problems and the lab of O1, Chapter 8: one group to the side, one up in the
plane of the page, one that comes forward and one that goes back.

    spot = centre(c, 3, 2, side=1, goes="Br")     # the group on the right; side=-1 is the mirror image, with it on the left
"""

import numpy as np
from _o1_08 import CENTRE, IN, OUT, ball, words


def formula(t):
    return r"$\mathrm{" + t + "}$"


def centre(c, x, y, side=1, goes="Br", colour=OUT, top="CH_3", front="C_2H_5", back="H", k=0.85, also=None, also_colour=IN):
    """also is a fifth group on the other side, for a wrong drawing. Gives the places of the centre, of the side group and of the other side."""
    p = lambda a, b: np.array([x + side * k * a, y + k * b])
    o, away = p(0, 0), p(-1.35, 0.12)
    c.segment(o, p(-0.42, 0.82), color="ink", width=1.3)
    n = np.array([0.0, 1.0])
    q = p(-0.82, -0.52)
    c.polygon([o, q + 0.11 * n, q - 0.11 * n], fill="ink", color=None)
    for t in np.linspace(0.3, 1, 6):
        m = o + t * (p(-0.16, -0.95) - o)
        c.segment(m - [0.12 * t, 0], m + [0.12 * t, 0], color="ink", width=0.9)
    c.segment(o, p(1.0, 0), color="ink", width=1.3)
    if also:
        c.segment(o, away, color="ink", width=1.3)
        words(c, *(away + [-side * 0.3, 0]), formula(also), also_colour)
    ball(c, o, 0.14, CENTRE)
    words(c, *p(-0.48, 1.12), formula(top))
    words(c, *(p(-1.1, -0.85)), formula(front))
    words(c, *p(-0.16, -1.25), formula(back))
    words(c, *(p(1.0, 0) + [side * 0.3, 0]), formula(goes), colour)
    return o, p(1.0, 0), away


def pair(c, x, y, colour=IN):
    for s in (0.09, -0.09):
        c.circle((x, y + s), 0.042, fill=colour, color=None, n=20)
