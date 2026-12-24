"""B1, Chapter 5, fig:fld-lattice. All 36 shapes of a chain of six beads on squares, with beads 1, 4 and 6 oily."""

import numpy as np
from _b1 import OILY, POLAR, PROTEIN, page, tint
from chb.figlib import FULL, figure

STEPS = ((1, 0), (0, 1), (-1, 0), (0, -1))
WET = (0, 3, 5)                                           # the oily beads, counted from 0


def shapes(n=6):
    """All ways of n beads on squares with the first step to the right; of a shape and its mirror image only the one that first turns up."""
    out = []

    def go(way):
        if len(way) == n:
            turn = next((y for _, y in way if y), 1)
            if turn > 0:
                out.append(tuple(way))
            return
        x, y = way[-1]
        for a, b in STEPS:
            if (x + a, y + b) not in way:
                go([*way, (x + a, y + b)])
    go([(0, 0), (1, 0)])
    return out


def contacts(way):
    return [(i, j) for i in WET for j in WET if j > i + 1 and abs(way[i][0] - way[j][0]) + abs(way[i][1] - way[j][1]) == 1]


@figure("b1-05-little-lattice-chain", size=(FULL, 2.9), kind="drawing",
        alt="36 small drawings in four rows of nine. Each is a chain of six beads on the corners of squares. Beads 1, 4 and 6 are ochre, the others green. Most drawings have no mark, seven have one short bar between two ochre beads that touch, "
            "and one drawing in a thick frame has two bars.")
def draw(c):
    page(c, FULL, 2.9)
    every = sorted(shapes(), key=lambda w: len(contacts(w)))
    assert len(every) == 36 and [sum(len(contacts(w)) == k for w in every) for k in (0, 1, 2)] == [28, 7, 1]
    s, wide, high = 0.225, 1.47, 1.72
    for k, way in enumerate(every):
        p = np.array(way, float)
        if np.ptp(p[:, 1]) > np.ptp(p[:, 0]):
            p = p[:, ::-1] * (1, 1)
        p = s * (p - (p.max(axis=0) + p.min(axis=0)) / 2) + (0.85 + wide * (k % 9), 6.3 - high * (k // 9))
        x, y = 0.85 + wide * (k % 9), 6.3 - high * (k // 9)
        best = len(contacts(way)) == 2
        c.rounded_rect(x - 0.66, y - 0.76, x + 0.66, y + 0.76, 0.08, color=PROTEIN if best else "light", width=2.6 if best else 0.7, fill=tint(PROTEIN, 0.9) if best else None)
        for i, j in contacts(way):
            c.segment(p[i], p[j], color=OILY, width=3.2)
        c.path(p, color="muted", width=1.1)
        for i, q in enumerate(p):
            colour = OILY if i in WET else POLAR
            c.circle(q, 0.082, n=20, fill=colour if i in WET else tint(colour, 0.6), color=colour, width=0.8)
