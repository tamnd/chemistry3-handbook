"""P3, Chapter 7, fig:pot-problem-tree. Water on the way from the soil through a tree to the air."""

from _p3 import page
from _p3_07 import GIBBS, WATER, tint, words

from chb.figlib import BACK, FULL, MARK, figure

COLOURS = "real"
LEAF = "#4D7C0F"


@figure("p3-07-problem-tree", size=(FULL, 3.0), kind="energy-profile",
        alt="On the left a tree 20 m high on moist soil, with a blue arrow from the roots through the trunk to a leaf and out into the air. "
            "On the right three levels of the water potential that go down like stairs: soil, leaf, air. Their numbers are left out.")
def tree(c):
    page(c, FULL, 3.0)
    c.path([(0.3, 0.4), (5.9, 0.4), (5.9, 1.3), (0.3, 1.3)], closed=True, color=None, fill="#D8C3A5", layer=BACK)
    c.segment((0.3, 1.3), (5.9, 1.3), color="#8A6A3B", width=1.0)
    c.path([(2.75, 1.3), (2.9, 3.4), (3.3, 3.4), (3.45, 1.3)], closed=True, color="#7A5533", width=0.8, fill="#B08968", layer=BACK)
    for x, y, r in ((2.1, 4.2, 0.95), (4.1, 4.2, 0.95), (3.1, 5.2, 1.15), (3.1, 4.0, 0.9)):
        c.circle((x, y), r, color=None, fill=tint(LEAF, 0.6), layer=BACK)
    for dx, y in ((-0.9, 0.75), (-0.3, 0.6), (0.5, 0.65), (1.0, 0.8)):
        c.path([(3.1 + 0.2 * dx, 1.3), (3.1 + dx, y)], color="#7A5533", width=1.3)
    c.path([(3.1, 0.85), (3.1, 4.6), (4.6, 5.1)], color=WATER, width=1.8, layer=MARK)
    c.arrow((4.6, 5.1), (5.9, 5.55), color=WATER, width=1.8, layer=MARK)
    c.arrow((0.75, 1.3), (0.75, 6.3), width=0.8)
    c.arrow((0.75, 6.3), (0.75, 1.3), width=0.8)
    words(c, (0.85, 2.3), "20 m", pos="right", gap=1)
    words(c, (5.3, 0.85), "soil", size="footnotesize")
    words(c, (5.45, 6.0), "air", size="footnotesize")
    words(c, (3.1, 5.6), "leaf", size="footnotesize")
    c.arrow((7.3, 0.7), (7.3, 6.6), color=GIBBS, width=0.9)
    c.text((7.3, 6.6), "$\\psi$ of the water", pos="above right", color=GIBBS, gap=1)
    ys = (5.9, 4.5, 1.2)
    for x, y, t in zip((8.4, 10.2, 12.0), ys, ("soil: ?", "leaf: ?", "air: ?"), strict=True):
        c.segment((x - 0.75, y), (x + 0.75, y), color=GIBBS, width=2.4)
        words(c, (x, y + 0.35), t)
    for x, a, b in ((9.3, ys[0], ys[1]), (11.1, ys[1], ys[2])):
        c.arrow((x, a), (x, b), color="muted", width=1.0)
