"""F7, Chapter 11, fig:oct-six-balls. One move of each kind that leaves a ball at its place."""

import math

from _f7_11 import MIRROR, SIX, TURN, arc3, ball, edges, page, paint, spot3, sticks

from chb.figlib import FULL, figure

KINDS = (("E", None, lambda p: p), ("C_4", 90, lambda p: (-p[1], p[0], p[2])), ("C_2", 180, lambda p: (-p[0], -p[1], p[2])),
         (r"\sigma_\mathrm{h}", ((0.98, 0.98, 0), (0.98, -0.98, 0)), lambda p: (p[0], p[1], -p[2])), (r"\sigma_\mathrm{d}", ((0.72, 0.72, 0), (0, 0, 1.05)), lambda p: (p[1], p[0], p[2])))


@figure("f7-11-six-balls-under-moves", size=(FULL, 2.1), kind="structure",
        alt="Five octahedra of six balls. Under E all six balls have a ring, because they stay. Under the quarter turn and the half turn about the upright axis two balls stay, the upper and the lower one. The level mirror keeps the four balls that lie in it. The upright mirror between two axes keeps the upper and the lower ball.")
def five(c):
    page(c, FULL, 2.1)
    for k, (name, how, f) in enumerate(KINDS):
        v = (28, 20, 0.95, (1.35 + 2.69 * k, 3.15))
        parts = edges(c, v) + sticks(c, v)
        stay = 0
        for p in SIX:
            same = math.dist(f(p), p) < 0.01
            stay += same
            parts += ball(c, v, p, 0.17, ring=TURN if same else None)
        if isinstance(how, int):
            a, b = spot3((0, 0, -1.5), v)[0], spot3((0, 0, 1.5), v)[0]
            parts.append((-90, lambda a=a, b=b: c.segment(a, b, color=TURN, width=1.2, dash="dashed")))
            parts += arc3(c, v, (0, 0, 1), (0.3, 1, 0), how, 0.42, high=1.4)
        elif how:
            u, w = how
            pts = [spot3(tuple((0.67 if "h" in name else 1.2) * (s * a + t * b) for a, b in zip(u, w, strict=True)), v)[0] for s, t in ((1, 1), (1, -1), (-1, -1), (-1, 1))]
            parts.append((-0.001, lambda pts=pts: c.path(pts, closed=True, fill=MIRROR, color=MIRROR, width=0.9, opacity=0.2)))
        paint(parts)
        c.label((v[3][0] - 0.35, 0.65), name, pos="center", color=MIRROR if "sigma" in name else TURN)
        c.text((v[3][0] + 0.4, 0.65), str(stay))
