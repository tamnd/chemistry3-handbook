"""F7, Chapter 5, fig:mtx-find-error. Three products of matrices, and one of them is wrong."""

import numpy as np
from _f7 import page
from _f7_05 import line, matrix, turn

from chb.figlib import WIDE, figure

C4, SX, DIAGONAL = np.array(turn(4))[:2, :2], line(0)[:2, :2], line(45)[:2, :2]
ROWS = (("1", C4, C4, np.array(turn(2))[:2, :2]), ("2", SX, C4, np.array([[0, 1], [1, 0]])), ("3", DIAGONAL, DIAGONAL, np.eye(2)))


@figure("f7-05-check-find-the-error", size=(WIDE, 1.75), kind="drawing",
        alt="Three products, by the rows of the squares. Product 1: 0, minus 1; 1, 0 times the same square is minus 1, 0; 0, minus 1. Product 2: 1, 0; 0, minus 1 times 0, minus 1; 1, 0 is 0, 1; 1, 0. Product 3: 0, 1; 1, 0 times the same square is 1, 0; 0, 1.")
def error(c):
    page(c, WIDE, 1.75)
    good = []
    for k, (name, a, b, result) in enumerate(ROWS):
        y = 3.72 - 1.5 * k
        c.text((1.6, y), name)
        for i, m in enumerate((a, b, result)):
            matrix(c, (3.4 + 2.5 * i, y), m)
        c.label((4.65, y), r"\cdot", pos="center")
        c.label((7.15, y), "=", pos="center")
        good.append(np.allclose(a @ b, result))
    assert good == [True, False, True]
