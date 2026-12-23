"""S14, Chapter 6, fig:shp-shape-fits-a-pocket. A small molecule in a hollow, and its mirror image at the same hollow."""

import math

import numpy as np
from _s14 import page
from _s14_06 import strike, tick

from chb.figlib import WIDE, figure, tint

ARMS = ((95, "round", 1.05), (215, "square", 0.95), (-30, "three", 1.1))
FILL_ = {"round": "#C8553D", "square": "#3F7CAC", "three": "#E0A33A"}


def end(kind, q, r, a):
    n, start = {"round": (48, 0), "square": (4, 45), "three": (3, 0)}[kind]
    r = r * {"round": 1.0, "square": 1.15, "three": 1.3}[kind]
    return [q + r * np.array([math.cos(math.radians(a + start + 360 * k / n)), math.sin(math.radians(a + start + 360 * k / n))]) for k in range(n)]


def piece(c, at, wide=0.0, flip=False, hollow=False):
    """The molecule, or with hollow=True the room that it needs, `wide` larger on all sides."""
    at = np.asarray(at, float)
    arms = [((180 - a) if flip else a, kind, r) for a, kind, r in ARMS]
    for a, _, r in arms:
        u = np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
        w = (0.09 + wide) * np.array([-u[1], u[0]])
        c.path([at + w, at + r * u + w, at + r * u - w, at - w], closed=True, fill="white" if hollow else "ink", color=None)
    c.circle(at, 0.24 + wide, fill="white" if hollow else tint("#374151", 0.2), color=None if hollow else "ink", width=0.8)
    for a, kind, r in arms:
        q = at + r * np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
        c.path(end(kind, q, 0.27 + wide, a), closed=True, fill="white" if hollow else tint(FILL_[kind], 0.15), color=None if hollow else "ink", width=0.8)


@figure("s14-06-shape-fits-a-pocket", size=(WIDE, 1.85), kind="drawing",
        alt="Two times the same grey block with a hollow that has a round, a square and a three-cornered end. Left, a small molecule with "
            "these three ends lies in the hollow: it fits. Right, its mirror image lies there: the square and the three-cornered end are "
            "exchanged and lie on the wall. It does not fit.")
def pocket(c):
    page(c, WIDE, 1.85)
    for x, flip, words in ((2.75, False, "it fits"), (8.05, True, "its mirror image does not")):
        c.rounded_rect(x - 2.2, 1.1, x + 2.2, 4.5, 0.55, fill=tint("#6B7280", 0.6), color="muted", width=0.9)
        piece(c, (x, 2.75), wide=0.12, hollow=True)
        piece(c, (x, 2.75), flip=flip)
        c.text((x, 0.72), words, size="small")
    tick(c, 2.75, 0.28)
    strike(c, 8.05, 0.28, 0.13)
