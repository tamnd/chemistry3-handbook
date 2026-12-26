"""M1, Chapter 12, fig:rop-check-end. A starter, a ring of lactide and three marked bonds."""

from _m1_12 import FULL, HEXAGON, LACTIDE, TWO, draw, figure, page, tag, words


@figure("m1-12-check-draw-the-end", size=(FULL, 1.6), kind="mechanism",
        alt="Left, the starter R-OH. Right, the ring of lactide with three marked bonds: a between the carbon atom of a C=O group and the oxygen atom of the ring, b between this oxygen atom and the CH group beside it, c between the same carbon atom and the other CH group.")
def f(c):
    page(c, FULL, 1.6)
    b, x, y = 0.75, 8.4, 2.05
    d, _ = draw(c, "[CH3:1][OH:2]", {1: (0, 0), 2: (0.866, 0.5)}, 3.2, 1.9, bond=b)
    tag(c, (3.2, 1.9), "R")
    words(c, 5.6, 2.05, "+")
    draw(c, LACTIDE, HEXAGON, x + b * HEXAGON[1][0], y + b * HEXAGON[1][1], bond=b)
    for t, p, q, dx, dy in (("a", 1, 2, -0.3, 0), ("b", 2, 3, -0.16, -0.27), ("c", 1, 6, -0.14, 0.28)):
        words(c, x + b * (HEXAGON[p][0] + HEXAGON[q][0]) / 2 + dx, y + b * (HEXAGON[p][1] + HEXAGON[q][1]) / 2 + dy, r"\textbf{" + t + "}", TWO)
