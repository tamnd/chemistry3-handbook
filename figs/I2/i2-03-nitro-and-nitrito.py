"""I2, Chapter 3, fig:cis-nitro-nitrito. The nitrite held by nitrogen and held by oxygen, with its free pairs."""

import math

from _i2_03 import atom, bond, metal, page, pair, panel, polar

from chb.figlib import FULL, figure


def way(p, q):
    return math.degrees(math.atan2(q[1] - p[1], q[0] - p[0]))


@figure("i2-03-nitro-and-nitrito", size=(FULL, 2.4), aspect="auto", kind="structure",
        alt="Two structures. On the left cobalt is bound to nitrogen, and two equal bonds, each a full and a broken line, lead to two oxygen atoms with two free "
            "pairs each. On the right cobalt is bound to an oxygen with two free pairs. Then come a single bond, a nitrogen with one free pair, a "
            "double bond, and the end oxygen with two free pairs.")
def nitro_and_nitrito(c):
    page(c, FULL, 2.4)
    for k in range(2):
        panel(c, 0.13 + 6.66 * k, 0.1, 6.67 + 6.66 * k, 6.0)
        c.text((3.4 + 6.66 * k, 0.95), r"\strut " + ("held by nitrogen", "held by oxygen")[k], gap=0)
        c.text((3.4 + 6.66 * k, 0.45), r"\strut five ammonia are not drawn", gap=0, color="mutedtext")
    co, n = (1.4, 3.5), (3.1, 3.5)
    ends = [polar(n, 1.6, s * 60) for s in (1, -1)]
    bond(c, co, n, 0.36, 0.32, width=2.0)
    for p, s in zip(ends, (1, -1), strict=True):
        bond(c, n, p, 0.32, 0.32, width=1.5)
        u = polar((0, 0), 0.14, s * 60 - s * 90)
        bond(c, (n[0] + u[0], n[1] + u[1]), (p[0] + u[0], p[1] + u[1]), 0.4, 0.4, width=1.5, dash="dashed")
        atom(c, p, "O", r=0.32)
        for a in (s * 60 + 55, s * 60 - 25 if False else s * 60 - 55):
            pair(c, p, a, r=0.47, element="O")
    atom(c, n, "N", r=0.32)
    metal(c, co, "Co", r=0.36)
    co = (7.9, 3.1)
    o = polar(co, 1.6, 32)
    m = polar(o, 1.6, -28)
    e = polar(m, 1.6, 37)
    bond(c, co, o, 0.36, 0.32, width=2.0)
    bond(c, o, m, 0.32, 0.32, width=1.5)
    bond(c, m, e, 0.32, 0.32, width=1.5, order=2, gap=0.07)
    atom(c, o, "O", r=0.32)
    atom(c, m, "N", r=0.32)
    atom(c, e, "O", r=0.32)
    for a in (62, 122):
        pair(c, o, a, r=0.47, element="O")
    pair(c, m, -85, r=0.47, element="N")
    for a in (95, -21):
        pair(c, e, a, r=0.47, element="O")
    metal(c, co, "Co", r=0.36)
