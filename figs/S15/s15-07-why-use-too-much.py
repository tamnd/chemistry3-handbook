"""S15, Chapter 7, fig:run-why-use-too-much. A dear reagent (squares) and a cheap one (circles), in equal numbers and with too much of the cheap one."""

from _s15 import COUNTS, STRUT, WATER, page

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch


def dear(c, x, y):
    c.rounded_rect(x - 0.24, y - 0.24, x + 0.24, y + 0.24, 0.03, width=0.8, fill=tint(COUNTS, 0.35))


def cheap(c, x, y):
    c.circle((x, y), 0.24, width=0.8, fill=tint(WATER, 0.65))


@figure("s15-07-why-use-too-much", size=(FULL, 2.4), kind="drawing",
        alt="Squares are the dear reagent, circles the cheap one. Left box, five of each: four pairs have formed, and one square and one circle lie far from each other. "
            "Right box, five squares and nine circles: five pairs have formed, and four circles are left over.")
def f(c):
    page(c, FULL, 2.4)
    for x, pairs, squares, circles, words in ((0.2, [(1.0, 4.2), (2.9, 4.4), (4.4, 3.1), (2.2, 2.9)], [(0.9, 1.95)], [(5.4, 4.5)], "one dear piece has no partner"),
                                              (6.95, [(1.0, 4.2), (2.9, 4.4), (4.6, 3.1), (2.2, 2.9), (0.95, 1.95)], [], [(5.4, 4.5), (4.2, 4.2), (3.4, 2.1), (5.6, 2.0)], "all of the dear one is used")):
        ch.box(c, x, 1.4, x + 6.2, 5.0)
        for u, v in pairs:
            dear(c, x + u - 0.26, v)
            cheap(c, x + u + 0.26, v)
        for u, v in squares:
            dear(c, x + u, v)
        for u, v in circles:
            cheap(c, x + u, v)
        c.text((x + 3.1, 5.4), STRUT + ("equal numbers" if x < 1 else "more of the cheap one"))
        c.text((x + 3.1, 1.0), STRUT + words)
    dear(c, 3.9, 0.38)
    c.text((4.25, 0.38), STRUT + "dear", pos="right", gap=0)
    cheap(c, 7.6, 0.38)
    c.text((7.95, 0.38), STRUT + "cheap", pos="right", gap=0)
