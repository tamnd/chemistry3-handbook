"""O3, Chapter 5, fig:hid-hidden-valley. A low pass, a shallow valley, a high pass; drawn by eye."""

from _o3 import IN, OUT, STRUT
from _o3_05 import a_ball, b_ball, math, np, page, pair, pl, product

from chb.figlib import FULL, figure


@figure("o3-05-hidden-valley", size=(FULL, 2.25), kind="energy-profile",
        alt="An energy curve. From A and B over a low pass into a shallow valley with the pair AB, then over a much higher pass down to the product P.")
def views(c):
    page(c, FULL, 2.25)
    f = pl.Frame(c, (0, 10), (0, 6), box=(1.0, 0.95, 12.9, 5.0))
    f.axes("", "", "", "", xticks=(), yticks=(), over=0.2, grid=False)
    c.text((0.9, 5.42), STRUT + "energy", pos="right", gap=0)
    c.text((6.9, 0.55), STRUT + "progress of the reaction", color="mutedtext")
    marks = ((0.3, 2.6), (1.5, 2.6), (2.9, 3.5), (4.2, 2.0), (6.4, 5.4), (8.4, 0.8), (9.7, 0.8))
    pts = []
    for (x0, y0), (x1, y1) in zip(marks, marks[1:], strict=False):
        for s in np.linspace(0, 1, 41):
            pts.append(tuple(f(x0 + s * (x1 - x0), y0 + (y1 - y0) * (1 - math.cos(math.pi * s)) / 2)))
    c.path(pts, color="ink", width=1.6)
    a_ball(c, *f(0.65, 3.0), 0.17)
    b_ball(c, *f(1.05, 3.15), 0.17)
    c.text(tuple(f(0.85, 2.15)), STRUT + "A + B")
    pair(c, *f(4.2, 2.45), 0.17)
    c.text(tuple(f(4.2, 1.55)), STRUT + "pair AB")
    product(c, *f(9.1, 1.25), 0.17)
    c.text(tuple(f(9.1, 0.4)), STRUT + "P")
    p, q = f(3.75, 3.2), f(2.95, 3.95)
    c.path([tuple(p), tuple(f(3.45, 3.85)), tuple(q)], color=OUT, width=1.1, arrow="->")
    c.text(tuple(f(3.1, 4.35)), STRUT + "back: easy, and often", color=OUT)
    c.path([tuple(f(4.75, 3.5)), tuple(f(5.2, 4.6)), tuple(f(5.75, 5.3))], color=IN, width=1.1, arrow="->")
    c.text(tuple(f(5.0, 5.3)), STRUT + "on: rarely", color=IN, pos="left", gap=0)
