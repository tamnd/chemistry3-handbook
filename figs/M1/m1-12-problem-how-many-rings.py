"""M1, Chapter 12, fig:rop-problem-rings. The ring from two acids with its two groups."""

from _m1_12 import FULL, HEXAGON, LACTIDE, ONE, TWO, draw, figure, page, tag

WIDE = 0.6 * FULL


@figure("m1-12-problem-how-many-rings", size=(WIDE, 1.45), kind="structure",
        alt="The ring from two acids: six atoms, two ester groups on opposite sides. The upper carbon atom between them has the group R and the lower one the group R prime.")
def f(c):
    page(c, WIDE, 1.45)
    b, x, y = 0.75, 2.54 * WIDE / 2, 1.85
    draw(c, LACTIDE, HEXAGON, x + b * HEXAGON[1][0], y + b * HEXAGON[1][1], bond=b)
    tag(c, (x, y + 2 * b), "R", ONE, 0.22)
    tag(c, (x, y - 2 * b), "R$'$", TWO, 0.24)
