"""M1, Chapter 14: a small molecule with two hands joins two chains."""

import math

from _m1_14 import ONE, RIGHT, TWO, WRONG, arrow, beads, page, words

from chb.figlib import FULL, figure

def hand(c, x, y, a, ink):
    """An open hand: a stroke in the direction a and a fork at its end."""
    p = (x + 0.42 * math.cos(a), y + 0.42 * math.sin(a))
    c.segment((x, y), p, color=ink, width=1.6)
    for s in (-0.7, 0.7):
        c.segment(p, (p[0] + 0.2 * math.cos(a + s), p[1] + 0.2 * math.sin(a + s)), color=ink, width=1.6)

H = 2.3


@figure("m1-14-repair-with-two-hands", size=(FULL, H), aspect="auto", kind="particles",
        alt="Above: two rows of beads with the ends towards each other, and between them a small piece with a hand on each side. Below: one "
             "long row with the small piece in the middle. At the right a piece with three hands joins three rows and begins a net.")
def hands(c):
    page(c, FULL, H)
    y = 4.4
    beads(c, 0.5, y, 10)
    beads(c, 5.0, y, 10)
    for a in (0, math.pi):
        hand(c, 3.83, y, a, TWO)
    c.circle((3.83, y), 0.17, fill=TWO, color=TWO)
    words(c, 3.83, 5.2, "two chains", "ink")
    arrow(c, (3.83, 3.75), (3.83, 2.95))
    y = 2.3
    c.segment((2.8, y), (4.86, y), color=TWO, width=1.6)
    beads(c, 0.64, y, 10)
    beads(c, 4.86, y, 10)
    c.circle((3.83, y), 0.17, fill=TWO, color=TWO)
    words(c, 3.83, 1.55, "one chain: one joint takes back one cut", RIGHT)
    c.segment((8.0, 0.7), (8.0, 5.4), color="light", width=0.9)
    m = (10.8, 3.1)
    for a in (math.pi / 2, math.pi * 7 / 6, math.pi * 11 / 6):
        u = (math.cos(a), math.sin(a))
        c.segment(m, (m[0] + 0.55 * u[0], m[1] + 0.55 * u[1]), color=TWO, width=1.6)
        pts = [(m[0] + (0.55 + 0.24 * j) * u[0], m[1] + (0.55 + 0.24 * j) * u[1]) for j in range(6)]
        c.path(pts, color="ink", width=0.9)
        for q in pts:
            c.circle(q, 0.085, fill=ONE, color=ONE, width=0.5)
    c.circle(m, 0.17, fill=TWO, color=TWO)
    words(c, 10.8, 5.45, "three hands")
    words(c, 10.8, 0.9, "the beginning of a net", WRONG)
