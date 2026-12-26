"""F7, Chapter 6, fig:chr-third. The matrices of x and y for one move of each class, and the sums of their diagonals."""

import numpy as np
from _f7 import page
from _f7_05 import matrix
from _f7_06 import KIND, ROWS, TEX, TWO, tint

from chb.figlib import FULL, figure


@figure("f7-06-third-row-from-xy", size=(FULL, 1.9), kind="drawing",
        alt="Three squares of four numbers for x and y. For E the diagonal has 1 and 1, and the sum is 2. For C 3 it has minus one half twice, and the sum is minus 1. For the mirror sigma 1 it has 1 and minus 1, and the sum is 0.")
def third(c):
    page(c, FULL, 1.9)
    for k, n in enumerate(("E", "C3", "s1")):
        x = 2.3 + 4.45 * k
        c.label((x, 4.35), TEX[n], pos="center", color=KIND[n[0]])
        matrix(c, (x, 2.75), TWO[n], cell=(1.0, 0.78), shade=lambda i, j, n=n: tint(KIND[n[0]], 0.8) if i == j else None, heads=("x", "y"))
        total = round(np.trace(TWO[n]))
        assert total == ROWS["C3v"]["E"][k]
        c.text((x, 0.95), "the sum of the diagonal", size="small")
        c.label((x, 0.42), str(total), pos="center")
