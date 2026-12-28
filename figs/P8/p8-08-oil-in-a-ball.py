"""P8, Chapter 8: three molecules of oil go from the water into a ball. The ball grows, the oil stays what it is."""

from _p8_08 import BACK, EDGE, FULL, OILEDGE, WATER, chain, cut, figure, page, singles, tint, words
from _p8_ball import MAIN

OILS = ((0.0, 0.34, 8, 25), (-0.28, -0.3, 65, -20), (0.36, -0.36, 118, 30))


def oil(c, p, angle, bend):
    """One molecule of oil: a chain with no head, drawn with a dark edge."""
    pts = chain(p, angle, 0.78, 8, 0.05, bend)
    mid = (sum(q[0] for q in pts) / len(pts) - p[0], sum(q[1] for q in pts) / len(pts) - p[1])
    pts = [(q[0] - mid[0], q[1] - mid[1]) for q in pts]
    c.path(pts, color=OILEDGE, width=4.2, layer=MAIN)
    c.path(pts, color="#FDE68A", width=2.0, layer=MAIN)


@figure("p8-08-oil-in-a-ball", size=(FULL, 2.7), kind="particles",
        alt="Left: a ball of soap molecules, cut open, and three molecules of oil outside in the water. An arrow. Right: the same ball, a little "
            "wider, with the three molecules of oil in its middle between the tails. The oil molecules look the same as before.")
def load(c):
    page(c, FULL, 2.7)
    c.path([(0.15, 0.15), (13.3, 0.15), (13.3, 6.7), (0.15, 6.7)], closed=True, color=None, fill=tint(WATER, 0.86), layer=BACK)
    a, b = (2.75, 3.2), (10.35, 3.2)
    small = cut(c, a, 18, -1, 1.35, 0.19, core=0.15, bend=26, width=1.2)
    large = cut(c, b, 18, -1, 1.35, 0.19, core=0.5, bend=26, width=1.2)
    assert small < large < 1.25 * small
    for x, y, t, bend in ((5.25, 5.35, 8, 25), (5.75, 1.05, 65, -20), (6.1, 5.0 - 0.55, 118, 30)):
        oil(c, (x, y), t, bend)
    for x, y, t, bend in OILS:
        oil(c, (b[0] + x, b[1] + y), t, bend)
    c.segment((5.65, 3.0), (7.35, 3.0), arrow="->", width=2.2, color=EDGE)
    words(c, 3.55, 6.15, "oil in the water", colour=OILEDGE)
    words(c, 10.35, 6.15, "oil in a dry place", colour=OILEDGE)
    singles(c, [(7.2, 1.2, 60), (0.6, 5.7, 20)], length=1.2, r=0.17, width=1.2)
