"""P1, Chapter 10, fig:lew-benzene-equal-sides. Benzene: two drawings, one ring with equal sides, and three lengths to scale."""

import numpy as np
from _p1_10 import LENGTH, MARK

from chb.figlib import FULL, figure

HEX = [np.array([np.cos(np.radians(90 - 60 * k)), np.sin(np.radians(90 - 60 * k))]) for k in range(6)]
D = (LENGTH["C2H6"], LENGTH["C6H6"], LENGTH["C2H4"])
assert D == (153.6, 139.7, 133.9) and round((D[0] + D[2]) / 2, 2) == 143.75


def ring(c, o, r, first=None):
    v = [np.array(o) + r * h for h in HEX]
    for k in range(6):
        p, q = v[k], v[(k + 1) % 6]
        c.segment(p, q, width=1.2)
        if first is not None and k % 2 == first:
            m = (p + q) / 2
            w = (np.array(o) - m) / np.hypot(*(np.array(o) - m))
            u = (q - p) / np.hypot(*(q - p))
            c.segment(p + 0.12 * w + 0.12 * u, q + 0.12 * w - 0.12 * u, width=1.2)


@figure("p1-10-benzene-equal-sides", size=(FULL, 1.75), kind="structure",
        alt="Benzene drawn as a ring of six carbon atoms with three double lines, and beside it with the double lines at the other "
            "three sides, with a two-headed arrow between them. Then a ring with a dashed circle and equal sides of 139.7 "
            "picometres. On the right three bars to scale: C-C in ethane 153.6, in benzene 139.7, in ethene 133.9.")
def benzene(c):
    c.fixed = 1.0
    r = 0.78
    ring(c, (0.9, 0), r, 0)
    ring(c, (3.7, 0), r, 1)
    for a, b in ((1.9, 2.7), (2.7, 1.9)):
        c.arrow((a, 0), (b, 0), width=1.3)
    ring(c, (6.4, 0), r)
    c.circle((6.4, 0), 0.5, n=80, width=1.1, dash="dashed", color=MARK)
    c.text((2.3, -1.25), "two drawings", pos="center", color=MARK)
    c.text((6.4, -1.25), "one molecule", pos="center", color=MARK)
    k = 0.0165
    for y, d, w in zip((0.75, 0.0, -0.75), D, ("ethane", "benzene", "ethene"), strict=True):
        x = 9.45
        c.text((x - 0.15, y), w, pos="left", gap=0, color=MARK if w == "benzene" else "ink")
        for s in (x, x + k * d):
            c.segment((s, y - 0.12), (s, y + 0.12), width=1.0)
        c.segment((x, y), (x + k * d, y), width=1.6, color=MARK if w == "benzene" else "ink")
        c.text((x + k * d + 0.12, y), f"{d}", pos="right", gap=0, color=MARK if w == "benzene" else "ink")
    c.text((10.7, -1.25), "C to C, to scale, in pm", pos="center", color=MARK)
