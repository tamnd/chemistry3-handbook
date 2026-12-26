"""M1, Chapter 10: error living is alive."""

import math

from _m1_10 import MARK, ONE, WRONG, arrow, bead, hook, page, strand, tint, words

from chb.figlib import FULL, figure


H = 1.55


@figure("m1-10-error-living-is-alive", size=(FULL, H), aspect="auto", kind="story",
        alt="Left, struck out: a chain of beads with eyes and small legs, like a caterpillar. Right: a chain that ends in a pair of electrons, and a new unit that comes to this end.")
def alive(c):
    page(c, FULL, H)
    body = [(1.6 + 0.36 * j, 2.1 + 0.16 * math.sin(1.1 * j)) for j in range(10)]
    c.path(body, color="ink", width=1.0)
    for x, y in body[:-1]:
        for s in (-0.05, 0.05):
            c.segment((x + s, y - 0.12), (x + 2.2 * s, y - 0.34), color="ink", width=0.8)
    for p in body[:-1]:
        bead(c, p, "a", 0.14)
    x, y = body[-1]
    c.circle((x + 0.06, y + 0.03), 0.24, fill=tint(ONE, 0.6), color=ONE, width=1.0, layer=MARK)
    for s in (-0.02, 0.16):
        c.circle((x + s, y + 0.1), 0.035, fill="ink", color=None, layer=MARK)
        c.segment((x + s, y + 0.27), (x + 1.5 * s + 0.02, y + 0.46), color="ink", width=0.8)
    c.segment((1.2, 1.3), (5.5, 2.95), color=WRONG, width=2.0, layer=MARK)
    words(c, 3.3, 0.5, "it lives, like an animal", "mutedtext")
    c.segment((6.75, 0.3), (6.75, 3.6), color="light", width=0.8)
    p = strand(c, 7.6, 2.1, 9, "pair", step=0.32, r=0.125)
    bead(c, (p[0] + 1.35, p[1]), "a", 0.125)
    arrow(c, (p[0] + 1.1, p[1]), (p[0] + 0.32, p[1]))
    hook(c, 12.9, 2.1)
    words(c, 9.9, 0.5, "its end is ready for the next unit")
