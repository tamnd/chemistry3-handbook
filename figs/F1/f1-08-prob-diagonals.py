"""F1, Chapter 8, fig:vec-prob-diagonals. The floor of the box of ice with its two diagonals."""

import numpy as np
from _f1_08 import EDGE_A, FIRST, SECOND, floor

from chb.figlib import WIDE, figure

LONG, SHORT = float(np.linalg.norm(floor(1, -1))), float(np.linalg.norm(floor(1, 1)))
assert (f"{LONG:.2f}", f"{SHORT:.3f}") == ("7.80", "4.506") and f"{EDGE_A * 2 ** 0.5:.2f}" == "6.37"


@figure("f1-08-prob-diagonals", size=(WIDE, 2.0), kind="drawing",
        alt="A slanting square with sides of 4.506 angstrom and the corners A, B, C and D. The angle at A is 120 degrees. The short diagonal goes from A to C and the long one from B to D.")
def prob_diagonals(c):
    c.fixed = 1.0
    k = 0.95
    a, b, d = (k * floor(*p) for p in ((0, 0), (1, 0), (0, 1)))
    e = k * floor(1, 1)
    c.polygon([tuple(p) for p in (a, b, e, d)], fill="light", color="ink", width=1.4)
    c.segment(tuple(a), tuple(e), color=FIRST, width=2.0)
    c.segment(tuple(b), tuple(d), color=SECOND, width=2.0)
    for p, name, side in ((a, "A", "left"), (b, "B", "right"), (e, "C", "right"), (d, "D", "left")):
        c.point(tuple(p), r=2.6)
        c.text(tuple(p), name, pos=side, gap=6)
    c.path([(0.55 * np.cos(t), 0.55 * np.sin(t)) for t in np.radians(np.linspace(0, 120, 40))], color="ink", width=0.9)
    c.text((0.5, 0.42), "120°", pos="right", gap=4)
    c.text(tuple((a + b) / 2), "4.506 Å", pos="below", gap=5)
