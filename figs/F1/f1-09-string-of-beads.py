"""F1, Chapter 9, fig:eig-string-of-beads. The four arrows of a chain of four as beads on sine curves."""

import math

import numpy as np

from _f1_09 import FIRST, KEEP, SECOND, num
from _f1_09c import chain, solve

from chb.figlib import FULL, figure

W, V = solve(chain(4))
A = math.sqrt(2 / 5)
for j in range(4):
    assert np.allclose(V[:, j], [A * math.sin((j + 1) * k * math.pi / 5) for k in range(1, 5)])


@figure("f1-09-string-of-beads", size=(FULL, 2.9), panels=4, cols=2, kind="graph",
        alt="Four pictures of a string between two walls with four beads at equal distances. In the first the dashed curve is one arch, in "
            "the second it goes up and down once, in the third it has three arches and in the fourth four. In every picture the beads lie "
            "on the curve.")
def string_of_beads(*cs):
    for j, c in enumerate(cs):
        k = np.linspace(0, 5, 201)
        c.path([(0, 0), (5, 0)], color="light", width=0.8)
        c.path([(u, 1.15 * math.sin((j + 1) * u * math.pi / 5)) for u in k], color="muted", width=1.0, dash="dashed")
        q = [(0, 0)] + [(i + 1, 1.15 * V[i, j] / A) for i in range(4)] + [(5, 0)]
        c.path(q, color=KEEP, width=1.0)
        for p in q[1:-1]:
            c.circle(p, 0.15, color=FIRST if p[1] > 0 else SECOND, fill=FIRST if p[1] > 0 else SECOND)
        for x in (0, 5):
            c.path([(x, -0.6), (x, 0.6)], color="ink", width=1.6)
        c.view(-0.4, 5.4, -1.35, 1.35)
        c.caption = f"x = {num(W[j], 3)}, half waves: {j + 1}"
