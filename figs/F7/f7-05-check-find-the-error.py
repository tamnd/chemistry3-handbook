"""F7, Chapter 5, fig:mtx-find-error. Three products of matrices, and one of them is wrong."""

import numpy as np
from _f7 import page
from _f7_05 import line, matrix, turn

from chb.figlib import FULL, figure

C4, SX, DIAGONAL = np.array(turn(4))[:2, :2], line(0)[:2, :2], line(45)[:2, :2]
ROWS = (("1", C4, C4, np.array(turn(2))[:2, :2]), ("2", SX, C4, np.array([[0, 1], [1, 0]])), ("3", DIAGONAL, DIAGONAL, np.eye(2)))


@figure("f7-05-check-find-the-error", size=(FULL, 1.2), kind="drawing",
        alt="Three products, by the rows of the squares. Product 1: 0, minus 1; 1, 0 times the same square is minus 1, 0; 0, minus 1. Product 2: 1, 0; 0, minus 1 times 0, minus 1; 1, 0 is 0, 1; 1, 0. Product 3: 0, 1; 1, 0 times the same square is 1, 0; 0, 1.")
def error(c):
    page(c, FULL, 1.2)
    good = []
    for k, (name, a, b, result) in enumerate(ROWS):
        x = 0.72 + 4.5 * k
        for i, m in enumerate((a, b, result)):
            matrix(c, (x + 1.5 * i, 1.2), m, cell=(0.42, 0.52), size="small")
        c.label((x + 0.75, 1.2), r"\cdot", pos="center")
        c.label((x + 2.25, 1.2), "=", pos="center", size="small")
        c.text((x + 1.5, 2.55), name)
        if k:
            c.segment((x - 0.75, 0.4), (x - 0.75, 2.7), color="light", width=0.9)
        good.append(np.allclose(a @ b, result))
    assert good == [True, False, True]
