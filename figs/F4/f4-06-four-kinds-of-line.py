"""F4, Chapter 6, fig:dep-lines. The four lines of a drawing with depth, and the same bond seen from the edge of the page."""

import numpy as np
from _f4_06 import bond, page

from chb.figlib import FULL, figure

COLUMNS = (("plain line", "-", ((0, 1),), "in the page"), ("full wedge", "w", ((-0.74, 0.57),), "toward you"),
           ("broken wedge", "h", ((0.74, 0.57),), "away from you"), ("wavy line", "~", ((-0.74, 0.57), (0.74, 0.57)), "not known, or both"))


def eye(c, p, s=0.24):
    x, y = p
    c.path([(x - s, y), (x, y + 0.62 * s), (x + s, y), (x, y - 0.62 * s)], closed=True, smooth=False, width=0.8, fill="white")
    c.circle((x + 0.3 * s, y), 0.34 * s, n=24, fill="ink", color=None)


@figure("f4-06-four-kinds-of-line", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Four columns: plain line, full wedge, broken wedge and wavy line. Under each stands a side view, with your eye at "
            "the left of the page and the page as an upright line. The plain bond lies in the page, the full wedge comes to "
            "the eye, the broken wedge goes away from it, and for the wavy line both are possible.")
def four_kinds_of_line(c):
    page(c, FULL, 2.75)
    for k, (name, kind, ways, says) in enumerate(COLUMNS):
        x = 1.75 + 3.33 * k
        c.text((x, 6.55), name)
        bond(c, (x - 0.55, 5.3), (x + 0.45, 5.9), kind)
        c.circle((x - 0.55, 5.3), 0.05, n=16, fill="ink")
        o = np.array([x + 0.1, 2.3])
        c.segment(o + (0, -0.85), o + (0, 1.6), color="light", width=2.4)
        eye(c, (x - 1.45, 2.75))
        for w in ways:
            end = o + 1.05 * np.asarray(w, float)
            c.segment(o, end, width=1.0, dash="solid" if len(ways) == 1 else "dashed")
            c.circle(end, 0.13, n=24, fill="accent", color="accent")
        c.circle(o, 0.09, n=20, fill="ink")
        c.text((x, 0.65), says, color="mutedtext")
    c.text((1.3, 4.45), "from the edge", color="muted")
    c.path([(0.2, 4.75), (13.2, 4.75)], color="light", width=0.6)
