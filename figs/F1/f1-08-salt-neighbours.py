"""F1, Chapter 8, fig:vec-salt-neighbours. One eighth of the box of salt, with three distances (swanson1953)."""

import itertools
import math

import numpy as np
from _f1_08 import FIRST, SECOND, SUM, Stage

from chb.figlib import WIDE, figure

EDGE = 5.6402
FAR = [f"{EDGE / 2 * math.sqrt(n):.3f}" for n in (1, 2, 3)]
assert FAR == ["2.820", "3.988", "4.885"]


@figure("f1-08-salt-neighbours", size=(WIDE, 3.0), kind="crystal",
        alt="A small cube with sodium and chloride ions at its corners in turn. From the sodium at the front lower left corner one way "
            "goes along an edge to a chloride, 2.820 angstrom. One goes along the diagonal of the floor to a sodium, 3.988. One goes through "
            "the cube to a chloride, 4.885.")
def salt_neighbours(c):
    s = Stage(c, turn=-28, tilt=20, scale=2.7)
    for p in itertools.product((0, 1), repeat=3):
        q = np.array([p[0], p[1], -p[2]], float)
        for k in range(3):
            if p[k] == 0:
                step = np.zeros(3)
                step[k] = -1 if k == 2 else 1
                s.line(q, q + step, color="muted", width=0.9)
        s.ball(q, "Na" if sum(p) % 2 == 0 else "Cl", 0.3, lift=0.2)
    o = np.zeros(3)
    ends = [np.array([1.0, 0, 0]), np.array([1.0, 0, -1.0]), np.array([1.0, 1.0, -1.0])]
    for e, colour in zip(ends, (FIRST, SECOND, SUM), strict=True):
        s.arrow(o, e, start=0.3, end=0.3, color=colour, width=2.0, lift=0.15)
    s.show()
    for e, colour, far, share, side in zip(ends, (FIRST, SECOND, SUM), FAR, (1, 1, 1), ("below", "right", "right"), strict=True):
        c.text(s.at(share * e), far, pos=side, gap=12, color=colour)
