"""O2, Chapter 1, fig:mov-directions. Three ways to C=O, from the edge of the molecule."""

import math

import numpy as np
from _o2 import CENTRE, IN, RIGHT, cross, hook, page
from _o2_01 import edge, petal, say

from chb.figlib import FULL, figure

H = 2.35


def partner(c, p, toward, ink=IN):
    """A partner with a lone pair that looks to a place."""
    p = np.asarray(p, float)
    u = np.asarray(toward, float) - p
    u = u / np.linalg.norm(u)
    n = np.array([-u[1], u[0]])
    c.circle(p, 0.27, color=ink, width=1.1, fill="white")
    c.label(p, "\\mathrm{Nu}", pos="center", color=ink)
    for s in (0.08, -0.08):
        c.circle(p + 0.4 * u + s * n, 0.035, color=None, fill=ink)
    return p + 0.52 * u, u


@figure("o2-01-not-from-the-front", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Three pictures of C=O from the edge with the empty cloud at carbon. First, the partner comes along the bond from the side of oxygen, with a cross. "
            "Second, it comes in the plane from the side of the H atoms, with a cross. Third, it comes from above the carbon atom at 105 degrees to the bond, with a tick.")
def ways(c):
    page(c, FULL, H)
    y = 2.6
    for k, (x, words) in enumerate(((1.3, "from the front"), (6.45, "in the plane"), (10.8, "from above"))):
        for s in (1, -1):
            petal(c, (x, y + 0.12 * s), (x - 0.27, y + 1.15 * s), 0.42, CENTRE, dash="dashed", filled=k == 2 and s == 1)
            petal(c, (x + 1.1, y + 0.12 * s), (x + 1.2, y + 0.7 * s), 0.26, "#B45309", dash="dashed", filled=False)
        edge(c, x, y, 1.1)
        goal, start = {0: ((x + 1.3, y), (x + 2.35, y)), 1: ((x - 0.85, y), (x - 1.8, y)),
                       2: ((x, y), (x + 2.45 * math.cos(math.radians(105)), y + 2.45 * math.sin(math.radians(105))))}[k]
        tip, u = partner(c, start, goal)
        c.arrow(tip, np.asarray(goal) - (0.95 if k == 2 else 0.1) * u, color=IN, width=1.2)
        say(c, x + 0.4, 0.45, words)
        if k < 2:
            cross(c, x + 0.4, 5.15, 0.2)
        else:
            t = np.radians(np.linspace(0, 105, 40))
            c.path([(x + 0.72 * math.cos(v), y + 0.72 * math.sin(v)) for v in t], color="ink", width=0.8)
            say(c, x + 0.72, y + 0.85, "105°", pos="right")
            hook(c, x + 1.5, 5.15, 0.24, RIGHT)
