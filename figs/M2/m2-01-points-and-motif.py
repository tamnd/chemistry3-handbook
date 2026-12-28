"""M2, Chapter 1, fig:cub-points-and-motif. A layer of salt as a sum: the points of a flat lattice, and one pair of ions on each."""

from _m2_01 import FULL, GREY, W, ball, mark, page, panels, words
from chb.figlib import figure

D = 0.56                                                       # half an edge on the page, cm
NA, CL = 0.17, 0.28


@figure("m2-01-points-and-motif", size=(FULL, 2.0), kind="crystal",
        alt="Left: thirteen points on a net. Middle: the basis, one chloride ion on a point and one sodium ion to the right of it. Right: the pair on every point gives a chessboard of ions.")
def f(c):
    page(c, FULL, 2.0)
    x = panels(c, (0.05, 4.75, 8.05, W - 0.05), 0.1, 4.4, ("lattice", "basis", "crystal"))
    pts = [(i, j) for i in range(-3, 4) for j in range(-2, 3) if (i + j) % 2 == 0]
    y = 2.45
    for i, j in pts:
        mark(c, (x[0] + 0.62 * i, y + 0.62 * j), 0.075)
    ball(c, (x[1] - 0.35, y), "Cl", 0.42, -1)
    ball(c, (x[1] + 0.6, y), "Na", 0.32, 1)
    mark(c, (x[1] - 0.35, y - 0.58), 0.075)
    seen = set()
    for i, j in pts:
        ball(c, (x[2] + D * (i - 0.5), y + D * j), "Cl", CL, show="none")
        ball(c, (x[2] + D * (i + 0.5), y + D * j), "Na", NA, show="none")
        mark(c, (x[2] + D * (i - 0.5), y + D * j), 0.06)
        seen |= {(i, j), (i + 1, j)}
    assert len(seen) == 2 * len(pts)                           # no place has two ions
    words(c, x[0], 0.45, "where?", GREY)
    words(c, x[1], 0.45, "what?", GREY)
    words(c, x[2], 0.45, "each point has its pair", GREY)
