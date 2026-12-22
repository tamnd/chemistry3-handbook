"""F1, Chapter 9, fig:eig-table-times-table. The product of two matrices: the second machine works on each column of the first."""

import numpy as np

from _f1_09 import FIRST, SECOND, M, matrix

from chb.figlib import FULL, figure

P = M @ M
assert np.allclose(P, [[0.662, 0.1859], [0.338, 0.8141]])


@figure("f1-09-table-times-table", size=(FULL, 2.6), kind="drawing",
        alt="The matrix with the rows 0.80, 0.11 and 0.20, 0.89 stands twice, and the result has the rows 0.662, 0.186 and 0.338, 0.814. "
            "In the upper line the first column is marked, with 0.80 times 0.80 plus 0.11 times 0.20 is 0.662. In the lower line the "
            "second column is marked, with 0.80 times 0.11 plus 0.11 times 0.89 is 0.186.")
def table_times_table(c):
    m = [[f"{v:.2f}" for v in r] for r in M]
    p = [[f"{v:.3f}" for v in r] for r in P]
    for y, j, colour, sums in ((2.7, 0, FIRST, ("0.80 · 0.80 + 0.11 · 0.20 = 0.662", "0.20 · 0.80 + 0.89 · 0.20 = 0.338")),
                               (0, 1, SECOND, ("0.80 · 0.11 + 0.11 · 0.89 = 0.186", "0.20 · 0.11 + 0.89 · 0.89 = 0.814"))):
        grey = tuple(colour if i == j else "muted" for i in range(2))
        matrix(c, (1.2, y), m, ("ink", "ink"), dx=1.1, dy=0.8, row=0)
        matrix(c, (4.0, y), m, grey, dx=1.1, dy=0.8, shade=(j,))
        c.text((5.55, y), "=", pos="center", gap=0)
        matrix(c, (7.2, y), p, grey, dx=1.25, dy=0.8, shade=(j,))
        for i, words in enumerate(sums):
            c.text((9.0, y + 0.4 - 0.8 * i), words, pos="right", gap=0, color=colour)
    c.text((1.2, 4.0), "second 15 min", pos="center", gap=0)
    c.text((4.0, 4.0), "first 15 min", pos="center", gap=0)
    c.text((7.2, 4.0), "30 min", pos="center", gap=0)
    c.view(-0.2, 15.2, -1.0, 4.3)
