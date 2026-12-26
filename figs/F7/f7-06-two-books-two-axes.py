"""F7, Chapter 6, fig:chr-two-books. Water in the plane yz and in the plane xz, and the name of the same motion."""

from _f7 import MIRROR, TURN, page
from _f7_05 import water
from _f7_06 import ROWS, X, Y, Z, row, signs, square

from chb.figlib import FULL, figure


@figure("f7-06-two-books-two-axes", size=(FULL, 2.45), kind="drawing",
        alt="Two book pages with the same molecule of water, one of its bonds with an arrow outward and the other with an arrow inward. In the first book y points to the right, z up and x to the reader. The numbers are 1, minus 1, minus 1, 1, and the row is B2. In the second book x points to the right, z up and y away from the reader. The numbers are 1, minus 1, 1, minus 1, and the row is B1.")
def books(c):
    page(c, FULL, 2.45)
    for k, (name, right, other, colors) in enumerate((("B2", "y", "x", (Y, X)), ("B1", "x", "y", (X, Y)))):
        x0 = 0.35 + 6.65 * k
        square(c, (x0, 1.75), (x0 + 6.1, 6.0), color="muted", fill="white", width=1.0)
        o, h1, h2 = water(c, (x0 + 2.2, 4.4), 1.35)
        for h, way in ((h1, 1), (h2, -1)):
            d = ((h[0] - o[0]), (h[1] - o[1]))
            n = (d[0] ** 2 + d[1] ** 2) ** 0.5
            e = (d[0] / n, d[1] / n)
            p, q = (h[0] + 0.36 * e[0], h[1] + 0.36 * e[1]), (h[0] + 1.0 * e[0], h[1] + 1.0 * e[1])
            c.arrow(p if way > 0 else q, q if way > 0 else p, color=TURN, width=2.0)
        a = (x0 + 4.65, 4.05)
        c.arrow(a, (a[0] + 0.95, a[1]), color=colors[0], width=1.8)
        c.arrow(a, (a[0], a[1] + 0.95), color=Z, width=1.8)
        c.circle(a, 0.17, color=colors[1], fill="white", width=1.4)
        if k == 0:
            c.circle(a, 0.05, color=None, fill=colors[1])
        else:
            for s in (-1, 1):
                c.segment((a[0] - 0.11, a[1] - 0.11 * s), (a[0] + 0.11, a[1] + 0.11 * s), color=colors[1], width=1.2)
        c.label((a[0] + 1.15, a[1]), right, pos="center", color=colors[0])
        c.label((a[0], a[1] + 1.2), "z", pos="center", color=Z)
        c.label((a[0] - 0.38, a[1] - 0.25), other, pos="center", color=colors[1])
        c.text((x0 + 4.75, 3.05), f"${other}$ points", size="small")
        c.text((x0 + 4.75, 2.6), ("to you", "away from you")[k], size="small")
        c.text((x0 + 3.05, 1.2), f"the numbers are {signs(ROWS['C2v'][name])}", size="small")
        c.label((x0 + 3.05, 0.55), r"\text{the row is}\ " + row(name), pos="center", color=MIRROR)
    assert ROWS["C2v"]["B2"] == (1, -1, -1, 1)
