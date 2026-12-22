"""P1, Chapter 12, fig:mag-same-total-density. Four mixes, or s and three p: the same cloud together."""

import numpy as np
from _p1_12 import CORNERS, DOWN, amplitude, body, turned

from chb.figlib import FULL, figure, tint

# the sum of the four squares in any direction, for both sets
rng = np.random.default_rng(12)
for v in rng.normal(size=(50, 3)):
    v = v / np.linalg.norm(v)
    assert abs(sum(amplitude(1 / 4, float(v @ e)) ** 2 for e in CORNERS) - 4) < 1e-12
    assert abs(1 + sum(amplitude(0, float(q)) ** 2 for q in v) - 4) < 1e-12


@figure("p1-12-same-total-density", size=(FULL, 2.4), kind="orbital",
        alt="Two rows with the same sum. Above: four sp3 orbitals that point to the corners of a tetrahedron add up to a ball. "
            "Below: the 2s orbital and three 2p orbitals add up to the same ball.")
def same_total(c):
    c.fixed = 1.0
    k, step = 0.27, 2.3
    for y, items in ((0, [(1 / 4, turned(v, 20, 22)) for v in CORNERS]),
                     (-2.75, [(1.0, (0, 1, 0))] + [(0.0, turned(v, 25, 20)) for v in ((1, 0, 0), (0, 1, 0), (0, 0, 1))])):
        for i, (w, v) in enumerate(items):
            body(c, (i * step, y), w, v, k)
            c.text((i * step + step / 2, y), "+" if i < 3 else "=", pos="center")
        c.circle((4 * step + 0.25, y), 4 * k, fill=tint(DOWN, 0.55), color=DOWN, width=0.8)
