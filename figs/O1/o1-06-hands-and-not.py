"""O1, Chapter 6, fig:mir-hands-and-not. A glove, a spoon, a screw, a cup and scissors, with the mirror plane where there is one."""

import numpy as np
from _o1_06 import RIGHT, STEEL, glove, page, plane, polar, screw, spoon, tint, words

from chb.figlib import FULL, figure

COLOURS = "real"


def scissors(c, x, y, s=1.0):
    """Open scissors. The upper blade is the one that comes from the left handle, so the mirror image has the other one above."""
    o = np.array([x, y + 1.0 * s])
    for turn, top in ((-16, False), (16, True)):
        u, v = polar(90 + turn), polar(turn)
        blade = [o + s * (a * u + b * v) for a, b in ((-0.25, -0.07), (1.05, 0.0), (0.95, 0.09), (-0.25, 0.09))]
        c.path([tuple(p) for p in blade], closed=True, fill=STEEL if top else "#AEB6C0", color="ink", width=0.8)
        ring = o - s * 0.62 * u
        c.circle(ring, 0.27 * s, n=50, color="ink", width=4.4)
        c.circle(ring, 0.27 * s, n=50, color="#B4453A", width=2.8)
    c.circle(o, 0.07 * s, n=24, fill="#5B6470", color="ink", width=0.6)


@figure("o1-06-hands-and-not", size=(FULL, 1.55), aspect="auto", kind="drawing",
        alt="A glove, a spoon, a screw, a cup with a handle, seen from above, and a pair of scissors. A broken line shows the mirror plane of the spoon and of the "
            "cup. The glove, the screw and the scissors have none.")
def hands(c):
    page(c, FULL, 1.55)
    at = [1.45 + 2.64 * k for k in range(5)]
    for k, x in enumerate(at):
        c.rounded_rect(x - 1.22, 0.62, x + 1.22, 3.85, 0.1, fill=tint(RIGHT if k in (0, 2, 4) else "#64748B", 0.92), color=None, layer=0)
    glove(c, at[0], 1.0, 1, 1.15)
    spoon(c, at[1], 1.05, 1.15)
    screw(c, at[2], 1.05, 1, 1.15)
    x, y = at[3] - 0.15, 2.25                             # the cup from above: the handle and the axis lie in the plane
    c.path([(x + 0.7, y - 0.12), (x + 1.12, y - 0.12), (x + 1.12, y + 0.12), (x + 0.7, y + 0.12)], closed=True, fill="#EEF2F6", color="ink", width=1.0)
    c.circle((x, y), 0.78, n=70, fill="#EEF2F6", color="ink", width=1.0)
    c.circle((x, y), 0.68, n=70, fill="white", color="ink", width=0.8)
    c.circle((x, y), 0.45, n=70, fill="#EEF2F6", color="muted", width=0.6)
    scissors(c, at[4], 1.25, 1.1)
    plane(c, at[1], 0.78, at[1], 3.7)
    plane(c, at[3] - 1.12, 2.25, at[3] + 1.12, 2.25)
    for x, name in zip(at, ("glove", "spoon", "screw", "cup, from above", "scissors"), strict=True):
        words(c, x, 0.3, name)


