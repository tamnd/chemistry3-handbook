"""F1, Chapter 9, fig:eig-fold. Three tables of the chapter with a line along the diagonal, and the pairs that meet when the table is folded."""

import numpy as np

from _f1_09 import CHAIN, KEEP, SECOND, matrix

from chb.figlib import FULL, figure

INK = ("ink", "ink", "ink")
assert np.allclose(CHAIN, [[-0.20, 0, 0], [0.20, -0.050, 0], [0, 0.050, 0]])


@figure("f1-09-fold", size=(FULL, 2.1), panels=3, kind="drawing",
        alt="Three tables with a grey band from the upper left to the lower right corner. The rows a, minus b and minus b, a: both numbers "
            "beside the band are equal. The rows 0, 1, 0 and 1, 0, 1 and 0, 1, 0: every pair is equal. The rows of the chain: 0.20 meets 0 "
            "and 0.050 meets 0.")
def fold(*cs):
    for c, rows, dx, dy, good, words in zip(
            cs, ([["a", "−b"], ["−b", "a"]], [["0", "1", "0"], ["1", "0", "1"], ["0", "1", "0"]],
                 [["−0.20", "0", "0"], ["0.20", "−0.050", "0"], ["0", "0.050", "0"]]),
            (1.5, 1.2, 1.35), (1.1, 0.8, 0.8), (True, True, False),
            ("two pendulums: symmetric", "three orbitals: symmetric", "the chain: not symmetric"), strict=True):
        n = len(rows)
        k = KEEP if good else SECOND
        c.path([(-n * dx / 2 + 0.12, n * dy / 2), (n * dx / 2 - 0.12, -n * dy / 2)], color="light", width=11)
        matrix(c, (0, 0), rows, INK, dx=dx, dy=dy)
        for i in range(n - 1):                         # the pair next to the diagonal
            p, q = np.array(((i + 1 - (n - 1) / 2) * dx, ((n - 1) / 2 - i) * dy)), np.array(((i - (n - 1) / 2) * dx, ((n - 1) / 2 - i - 1) * dy))
            for z in (p, q):
                c.rounded_rect(z[0] - 0.44 * dx, z[1] - 0.36 * dy, z[0] + 0.44 * dx, z[1] + 0.36 * dy, 0.12, color=k, width=1.2)
        c.view(-2.5, 2.5, -1.6, 1.6)
        c.caption = words
