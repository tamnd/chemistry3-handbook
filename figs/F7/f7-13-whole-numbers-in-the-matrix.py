"""F7, Chapter 13, fig:wlp-whole. A turn by 60 degrees in centimetres and in the steps of a hexagonal lattice."""

import math

import numpy as np
from _f7_13 import CELL, STEP, TURN, dots, grey_net, page

from chb.figlib import FULL, figure


@figure("f7-13-whole-numbers-in-the-matrix", size=(FULL, 2.5), kind="drawing",
        alt="The same turn by 60 degrees twice. On the left on squared paper, with a matrix that holds 0.5 and 0.866. On the right on a net of a hexagonal lattice, with a matrix that holds only 1, minus 1 and 0. Under both stands: sum 1.")
def f(c):
    page(c, FULL, 2.5)
    for k, x in enumerate((0.15, 6.95)):
        box, o = (x, 2.35, x + 6.35, 6.2), (x + 3.0, 3.2)
        a = 1.55
        B = a * (np.eye(2) if k == 0 else np.array(CELL["hexagonal"]).T)
        grey_net(c, B, box, o)
        if k:
            dots(c, B, box, o)
        p, q = np.array([a, 0.0]), a * (np.array([0.0, 1.0]) if k == 0 else np.array([-0.5, math.sqrt(3) / 2]))
        w = math.radians(60)
        R = np.array([[math.cos(w), -math.sin(w)], [math.sin(w), math.cos(w)]])
        for v in (p, q):
            c.arrow(o, tuple(np.array(o) + v), color=STEP, width=2.2)
            c.arrow(o, tuple(np.array(o) + R @ v), color=TURN, width=1.8, dash="dashed")
        M = np.linalg.inv(B) @ R @ B
        assert abs(np.trace(M) - 1) < 1e-9
        if k:
            assert np.allclose(M, [[1, -1], [1, 0]])
        name = (r"\begin{pmatrix} 0.5 & -0.866 \\ 0.866 & 0.5 \end{pmatrix}", r"\begin{pmatrix} 1 & -1 \\ 1 & 0 \end{pmatrix}")[k]
        c.label((x + 3.17, 1.5), name, pos="center")
        c.text((x + 3.17, 0.6), ("in centimetres: 0.5 + 0.5 = 1", "in steps of the lattice: 1 + 0 = 1")[k], size="small")
