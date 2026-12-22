"""F1, Chapter 9, fig:eig-check-by-hand. The arrow goes through the matrix, and a multiple of it comes out."""

import numpy as np

from _f1_09 import KEEP, OTHER, M, matrix

from chb.figlib import FULL, figure

ROWS = [[f"{v:.2f}" for v in r] for r in M]


@figure("f1-09-check-by-hand", size=(FULL, 1.5), kind="drawing",
        alt="Two checks side by side. The matrix times 11, 20 gives 8.8 plus 2.2 and 2.2 plus 17.8, which is 11, 20: one times the arrow. "
            "The matrix times 1, minus 1 gives 0.69, minus 0.69: 0.69 times the arrow.")
def check_by_hand(c):
    for x, v, mid, out, factor, colour in (
            (0, ("11", "20"), ("8.8 + 2.2", "2.2 + 17.8"), ("11", "20"), "1", KEEP),
            (9.9, ("1", "−1"), ("0.80 − 0.11", "0.20 − 0.89"), ("1", "−1"), "0.69", OTHER)):
        matrix(c, (x + 0.95, 0), ROWS, ("ink", "ink"), dx=0.95, dy=0.7)
        matrix(c, (x + 2.6, 0), [[v[0]], [v[1]]], (colour,), dx=0.6, dy=0.7)
        c.text((x + 3.25, 0), "=", pos="center", gap=0)
        matrix(c, (x + 4.85, 0), [[mid[0]], [mid[1]]], ("ink",), dx=2.3, dy=0.7)
        c.text((x + 6.4, 0), "=", pos="center", gap=0)
        c.text((x + 6.95 if factor == "1" else x + 7.1, 0), factor, pos="center", gap=0, color=colour)
        matrix(c, (x + 7.75 if factor == "1" else x + 8.0, 0), [[out[0]], [out[1]]], (colour,), dx=0.6, dy=0.7)
    c.text((4.0, 1.25), "the mixture at rest", pos="center", gap=0, color=KEEP)
    c.text((13.9, 1.25), "a surplus of α", pos="center", gap=0, color=OTHER)
    c.view(-0.3, 18.5, -0.95, 1.5)


assert np.allclose([0.80 * 11, 0.11 * 20, 0.20 * 11, 0.89 * 20], [8.8, 2.2, 2.2, 17.8])
