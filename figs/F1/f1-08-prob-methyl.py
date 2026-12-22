"""F1, Chapter 8, fig:vec-prob-methyl. Two CH3 groups on one bond, in line and turned by 60 degrees."""

import math

import numpy as np
from _f1_08 import SECOND, Stage

from chb.figlib import FULL, figure

CC, CH = 1.53, 1.09
HIGH, WIDE_ = CC + 2 * CH / 3, CH * 2 * math.sqrt(2) / 3


def hydrogens(side, turn):
    """Three H on the carbon at the left (side = -1) or at the right (side = 1)."""
    return [np.array([side * HIGH / 2, WIDE_ * math.cos(t), WIDE_ * math.sin(t)]) for t in np.radians([turn, turn + 120, turn + 240])]


def nearest(turn):
    return min(float(np.linalg.norm(p - q)) for p in hydrogens(-1, 0) for q in hydrogens(1, turn))


assert (f"{nearest(0):.2f}", f"{nearest(60):.2f}") == ("2.26", "2.48")


@figure("f1-08-prob-methyl", size=(FULL, 2.2), panels=2, kind="molecule-3d",
        alt="Ethane from the side, twice. On the left the hydrogens of the two groups stand in line. On the right one group is turned by 60 degrees. "
            "A dashed line joins the nearest pair of hydrogens of the two groups.")
def prob_methyl(left, right):
    for c, turn in ((left, 0), (right, 60)):
        s = Stage(c, turn=24, tilt=14, scale=1.05)
        p, q = np.array([-CC / 2, 0, 0]), np.array([CC / 2, 0, 0])
        s.line(p, q, color="ink", width=2.6)
        front, back = hydrogens(-1, 0), hydrogens(1, turn)
        for a, group in ((p, front), (q, back)):
            s.ball(a, "C", 0.3, lift=0.2)
            for h in group:
                s.line(a, h, color="ink", width=2.2)
                s.ball(h, "H", 0.24, lift=0.2)
        s.line(front[0], back[0], color=SECOND, width=1.6, dash="dashed", lift=-1.0)
        s.show()
        c.view(-2.0, 2.0, -1.25, 1.65)
        c.caption = "in line" if turn == 0 else "turned by 60°"
