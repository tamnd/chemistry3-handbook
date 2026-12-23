"""S14, Chapter 10, fig:ice-in-line. A straight hydrogen bond and a bent one."""

import math

from _s14 import MARK, PUSH, page
from _s14_10 import dots, step, water

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

LONG, HB = 1.3, 2.3                                # O to H, and H to O: the same in both pictures
BEND = 75


@figure("s14-10-in-line", size=(FULL, 2.4), kind="drawing",
        alt="Two pictures of two molecules of water. On the left O, H and O stand in one line. On the right the line has a bend at the H, the two O are nearer to each other, and "
            "two arrows push them apart.")
def bends(c):
    page(c, FULL, 2.4)
    c.text((0.3, 5.7), "(a)", pos="right", gap=0)
    c.text((6.9, 5.7), "(b)", pos="right", gap=0)
    a, b = (1.15, 3.1), (1.15 + LONG + HB, 3.1)
    h = water(c, a, 52.25, r=0.44, long=LONG, width=3.6, h=0.68)
    water(c, b, 0, r=0.44, long=LONG, width=3.6, h=0.68)
    dots(c, h[0], b, 0.3, 0.44, r=0.065, gap=0.21)
    a2 = (8.15, 2.35)
    up = 48
    h2 = water(c, a2, up + 52.25, r=0.44, long=LONG, width=3.6, h=0.68)
    b2 = step(h2[0], up - BEND, HB)
    water(c, b2, -5, r=0.44, long=LONG, width=3.6, h=0.68)
    dots(c, h2[0], b2, 0.3, 0.44, r=0.065, gap=0.21)
    ch.atom(c, b2, "O", r=0.44)
    d1, d2 = math.dist(a, b), math.dist(a2, b2)
    assert d2 < 0.85 * d1
    u = ((b2[0] - a2[0]) / d2, (b2[1] - a2[1]) / d2)
    for p, s in ((a2, 1), (b2, -1)):
        q = (p[0] + s * 0.62 * u[0], p[1] + s * 0.62 * u[1])
        c.arrow((q[0] + s * 0.62 * u[0], q[1] + s * 0.62 * u[1]), q, color=PUSH, width=2.0)
    for p, q, y in ((a, b, 1.45), (a2, b2, 1.45)):
        for v in (p, q):
            c.segment((v[0], y - 0.15), (v[0], v[1] - 0.55), color="muted", width=0.6)
        m = (p[0] + q[0]) / 2
        c.arrow((m - 0.6, y), (p[0] + 0.03, y), width=0.8)
        c.arrow((m + 0.6, y), (q[0] - 0.03, y), width=0.8)
        c.text((m, y), "O to O", size="small")
    c.text((3.0, 0.5), "straight: the two O far apart", size="small", color=MARK)
    c.text((9.9, 0.5), "bent: the two O are nearer, and push", size="small", color=PUSH)
