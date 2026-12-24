"""F7, Chapter 5, fig:mtx-error-sum. A quarter turn and a mirror with the same sum of the diagonal."""

import numpy as np
from _f7 import MIRROR, TURN, page
from _f7_05 import WATER, matrix, tint, turn

from chb.figlib import FULL, figure

CASES = (("C_4", np.array(turn(4)), TURN), (r"\sigma(xz)", WATER["sx"], MIRROR))


@figure("f7-05-error-trace-is-angle", size=(FULL, 1.6), kind="drawing",
        alt="Two squares of nine numbers with the diagonals marked. C 4 has the diagonal 0, 0, 1 and the sum 1. Sigma x z has the diagonal 1, minus 1, 1 and the sum 1 as well.")
def same_sum(c):
    page(c, FULL, 1.6)
    for k, (name, m, color) in enumerate(CASES):
        x = 3.0 + 6.9 * k
        c.label((x - 2.0, 1.95), name, pos="center", color=color)
        matrix(c, (x, 1.95), m, cell=(0.85, 0.78), heads=("x", "y", "z"), shade=lambda i, j, color=color: tint(color, 0.82) if i == j else None)
        c.text((x + 2.3, 1.95), "sum 1")
        assert round(np.trace(m)) == 1
