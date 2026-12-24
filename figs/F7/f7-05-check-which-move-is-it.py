"""F7, Chapter 5, fig:mtx-which-move. Four matrices to name."""

import numpy as np
from _f7 import page
from _f7_05 import INV, improper, line, matrix, turn

from chb.figlib import FULL, figure

FOUR = {"A": np.array(turn(4, k=3)), "B": np.array(INV), "C": line(45), "D": np.array(improper(3))}


@figure("f7-05-check-which-move-is-it", size=(FULL, 1.45), kind="drawing",
        alt="Four squares of nine numbers, by their rows. A: 0, 1, 0; minus 1, 0, 0; 0, 0, 1. B: minus 1 three times on the diagonal. C: 0, 1, 0; 1, 0, 0; 0, 0, 1. D: minus one half, minus root three over two, 0; root three over two, minus one half, 0; 0, 0, minus 1.")
def which(c):
    page(c, FULL, 1.45)
    for k, (name, m) in enumerate(FOUR.items()):
        x = 1.65 + 3.35 * k
        matrix(c, (x, 1.3), m, cell=(0.76, 0.64), heads=("x", "y", "z"))
        c.text((x, 3.25), name)
    assert np.allclose(FOUR["A"], [[0, 1, 0], [-1, 0, 0], [0, 0, 1]]) and np.allclose(FOUR["C"], [[0, 1, 0], [1, 0, 0], [0, 0, 1]])
