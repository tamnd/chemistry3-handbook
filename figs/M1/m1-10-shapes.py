"""M1, Chapter 10: shapes."""

import math

from _m1_10 import GREY, MARK, bead, page, strand, words

from chb.figlib import FULL, figure


H = 1.85


@figure("m1-10-shapes", size=(FULL, H), aspect="auto", kind="particles",
        alt="Five drawings of beads. A chain of light and dark beads. Four chains that begin at one grey point. A long chain with four side chains. A chain with many side chains "
            "close to each other. A closed ring with one grey mark.")
def shapes(c):
    page(c, FULL, H)

    def mark(x, y):
        c.polygon([(x - 0.1, y - 0.1), (x + 0.1, y - 0.1), (x + 0.1, y + 0.1), (x - 0.1, y + 0.1)], fill=GREY, color=GREY, width=0.6, layer=MARK)
    middle = 2.7
    for k, what in enumerate(("blocks", "star", "comb", "brush", "ring")):
        words(c, (1.35, 4.15, 6.95, 9.85, 12.35)[k], 0.45, what)
    strand(c, 0.15, middle, "bbbbbaaaaa", "", step=0.23)
    for k in range(4):
        a = math.radians(45 + 90 * k)
        at = [(4.15 + 0.24 * j * math.cos(a), middle + 0.24 * j * math.sin(a)) for j in range(7)]
        c.path(at, color="ink", width=1.0)
        for p in at[1:]:
            bead(c, p, "a", 0.09)
    mark(4.15, middle)
    for x0, n, every, long in ((5.75, 11, 3, 5), (8.65, 11, 1, 5)):
        y = middle - 0.75
        back = [(x0 + 0.24 * j, y) for j in range(n)]
        for j in range(0 if every == 1 else 1, n, every):
            up = [(back[j][0], y + 0.23 * i) for i in range(long + 2)]
            c.path(up, color="ink", width=1.0)
            for p in up[1:]:
                bead(c, p, "a", 0.085)
        c.path(back, color="ink", width=1.0)
        for j, p in enumerate(back):
            if every == 1 or j % every == 1:
                mark(*p)
            else:
                bead(c, p, "b", 0.09)
    ring = [(12.35 + 0.85 * math.sin(2 * math.pi * j / 20), middle + 0.85 * math.cos(2 * math.pi * j / 20)) for j in range(20)]
    c.polygon(ring, fill=None, color="ink", width=1.0)
    for p in ring[1:]:
        bead(c, p, "a", 0.09)
    mark(*ring[0])
