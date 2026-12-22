"""P2, Chapter 7, fig:cat-fold-lost. A chain of 44 links in its fold with a pocket, and the same chain opened by heat."""

import math

from _p2_07 import PEROXIDE, RED, YEAST

from chb.figlib import BACK, FULL, figure, tint

LINKS, STEP = 44, 0.42                                 # both chains have the same number of links of the same length


def walk(direction):
    """The places of the links when link i points in the direction direction(i), in radians."""
    x = y = 0.0
    out = [(x, y)]
    for i in range(LINKS - 1):
        a = direction(i)
        x, y = x + STEP * math.cos(a), y + STEP * math.sin(a)
        out.append((x, y))
    return out


def spiral():
    """Links of one length along a spiral that leaves a pocket in the middle."""
    a, out = 0.0, []
    for _ in range(LINKS):
        r = 0.95 + 0.62 * a / (2 * math.pi)
        out.append((r * math.cos(a), r * math.sin(a)))
        a += STEP / r
    return out


FOLDED = spiral()
OPEN = walk(lambda i: 1.15 * math.sin(0.62 * i) + 0.35 * math.sin(0.23 * i + 1))


def chain(c, spots, dx, dy):
    here = [(x + dx, y + dy) for x, y in spots]
    c.path(here, color=YEAST, width=1.6)
    for p in here:
        c.circle(p, 0.15, color=YEAST, width=0.7, fill=tint(YEAST, 0.4))
    return here


@figure("p2-07-fold-lost", size=(FULL, 2.0), kind="drawing",
        alt="Left a chain of 44 round links, wound up around an empty place, the pocket, with one molecule in it. Short dotted lines, the weak "
            "attractions, join the turns. An arrow marked heat leads to the right, where the same 44 links lie as a loose wavy chain with no pocket.")
def fold_lost(c):
    here = chain(c, FOLDED, 0, 0)
    for i, p in enumerate(here):                       # the nearest link of the next turn
        far = [q for j, q in enumerate(here) if j > i + 6]
        if far and i % 2 == 0:
            q = min(far, key=lambda q: math.dist(p, q))
            if math.dist(p, q) < 0.95:
                c.segment(p, q, color=RED, dash="dotted", width=1.0, layer=BACK)
    c.circle((0, 0), 0.42, color=PEROXIDE, width=0.8, fill=tint(PEROXIDE, 0.3))
    c.arrow((3.0, 0), (5.0, 0), color=RED, width=1.6)
    c.text((4.0, 0), "heat", pos="above", color=RED, gap=4)
    xs, ys = zip(*OPEN, strict=True)
    chain(c, OPEN, 5.9 - min(xs), -(min(ys) + max(ys)) / 2)
    wide = max(xs) - min(xs)
    c.text((0, -2.75), "folded: a pocket", pos="center")
    c.text((5.9 + wide / 2, -2.75), "open: the same links, no pocket", pos="center")
