"""M2, Chapter 1, fig:cub-planes. The planes (100), (110) and (111) of a cube next to the corner, with their distance from it."""

import math

import numpy as np
from _m2_01 import FULL, ONE, TWO, W, Scene, page, panels, words
from chb.figlib import figure

SETS = (("(100)", (1, 0, 0), [(1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1)], "$d = a$"),
        ("(110)", (1, 1, 0), [(1, 0, 0), (0, 1, 0), (0, 1, 1), (1, 0, 1)], r"$d = a/\sqrt{2} = 0.71\,a$"),
        ("(111)", (1, 1, 1), [(1, 0, 0), (0, 1, 0), (0, 0, 1)], r"$d = a/\sqrt{3} = 0.58\,a$"))
for _, n, pts, _ in SETS:
    assert all(np.dot(n, p) == 1 for p in pts)
assert (round(1 / math.sqrt(2), 2), round(1 / math.sqrt(3), 2)) == (0.71, 0.58)


@figure("m2-01-planes-100-110-111", size=(FULL, 2.2), kind="crystal",
        alt="Three cubes with a shaded plane and an arrow from the front corner to the plane. (100) is the right wall of the cube, and the arrow is a whole edge. (110) stands upright on the diagonal of the floor. (111) is a triangle that cuts off the corner.")
def f(c):
    page(c, FULL, 2.2)
    w = W / 3
    x = panels(c, (0.05, w + 0.03, 2 * w + 0.03, W - 0.05), 0.1, 4.95, [s[0] for s in SETS])
    for m, (_, n, pts, text) in zip(x, SETS, strict=True):
        s = Scene(c, (m, 2.8), 2.45, 30, 20)
        s.box(colour="muted")
        s.face(pts, ONE, 0.5, 0.6)
        s.point((0, 0, 0), 0.08, TWO)
        n = np.array(n, float)
        s.paint()
        c.arrow(s.on((0, 0, 0)), s.on(n / (n @ n)), color=TWO, width=1.8)
        words(c, m, 0.5, text)
