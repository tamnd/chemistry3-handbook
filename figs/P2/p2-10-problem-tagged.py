"""P2, Chapter 10, fig:sto-exr-tagged. For a problem: marked silver ions before and after the powder was shaken with them."""

import random

from _p2_10 import CLEAR, MARK, STONE_LINE, places

from chb.figlib import BACK, FULL, figure

TAGS = 50
GRAINS = ((0.9, 0.35, 1.9), (3.1, 0.35, 2.2), (5.6, 0.35, 1.8), (1.4, 2.7, 1.6), (4.0, 2.8, 1.9))


def outline(k):
    """A place on the rim of a grain, for the tag with the number k."""
    r = random.Random(100 + k)
    x, y, s = GRAINS[k % len(GRAINS)]
    t = r.random() * 4
    side, u = int(t), (t - int(t)) * s
    return [(x + u, y), (x + s, y + u), (x + s - u, y + s), (x, y + s - u)][side]


@figure("p2-10-problem-tagged", size=(FULL, 2.7), kind="drawing",
        alt="Two glasses with the same five grains of white powder. In the left one, before, fifty dots are spread in the water. "
            "In the right one, after, one dot is in the water and forty-nine sit on the rims of the grains.")
def tagged(c):
    for x0, after, words in ((1.5, False, "before"), (14.5, True, "after")):
        c.path([(x0, 0), (x0 + 8.4, 0), (x0 + 8.4, 8.0), (x0, 8.0)], closed=True, color=None, fill=CLEAR, layer=BACK)
        c.path([(x0, 8.9), (x0, 0), (x0 + 8.4, 0), (x0 + 8.4, 8.9)], width=1.1)
        for x, y, s in GRAINS:
            c.path([(x0 + x, y), (x0 + x + s, y), (x0 + x + s, y + s), (x0 + x, y + s)], closed=True, color=STONE_LINE, width=0.8,
                   fill="white")
        if after:
            spots = [(x0 + a, b) for a, b in (outline(k) for k in range(TAGS - 1))] + [(x0 + 6.4, 6.6)]
        else:
            spots = places(x0 + 0.1, 4.9, x0 + 8.3, 7.9, [0.13] * TAGS, seed=2, gap=0.08)
        assert len(spots) == TAGS
        for p in spots:
            c.circle(p, 0.13, color=None, fill=MARK)
        c.text((x0 + 4.2, -0.7), words)
    c.arrow((10.7, 4.0), (13.7, 4.0), width=1.4)
    c.text((12.2, 4.7), "shake")
