"""T4, Chapter 4, Section 2. Why the simple gas law fails under pressure: the molecules feel each other. Drawn as an idea."""

import random

from _t4_04 import FAR, FULL, figure, page, panel, pt, says, words

H = 2.5


def crowd(c, x0, y0, x1, y1, n, r, seed):
    """n molecules that do not overlap."""
    rnd, put = random.Random(seed), []
    kinds = (["H2", "H2", "NH3", "H2", "N2"] * n)[:n]
    while len(put) < n:
        x, y = rnd.uniform(x0 + 0.35, x1 - 0.35), rnd.uniform(y0 + 0.35, y1 - 0.35)
        if all((x - a) ** 2 + (y - b) ** 2 > (4.1 * r) ** 2 for a, b in put):
            put.append((x, y))
            pt.molecule(c, (x, y), kinds[len(put) - 1], r=r, turn=rnd.uniform(0, 180))
    return put


@figure("t4-04-molecules-in-a-crowd", size=(FULL, H), kind="particles",
        alt="Two boxes of the same size. Left, at low pressure, six molecules fly far from each other. Right, at high pressure, thirty molecules are crowded, and dotted lines show that ammonia molecules pull at their neighbours.")
def way(c):
    page(c, FULL, H)
    panel(c, 0.1, 0.1, 6.6, 6.2, "low pressure")
    panel(c, 6.85, 0.1, 13.35, 6.2, "high pressure")
    crowd(c, 0.5, 1.2, 6.2, 5.5, 6, 0.17, 3)
    put = crowd(c, 7.2, 1.2, 13.0, 5.5, 30, 0.17, 5)
    for k, p in enumerate(put):
        if k % 5 == 2:
            for q in sorted(put, key=lambda q, p=p: (q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2)[1:4]:
                c.segment(p, q, color=FAR, width=1.0, dash="dotted", layer=1)
    words(c, 3.35, 0.95, "Each one flies for itself.")
    words(c, 10.1, 0.95, "Neighbours pull at each other.")
    says(c, 13.2, 0.4, "drawn as an idea")
