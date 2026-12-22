"""F1, Chapter 8, fig:vec-ice-cell. The cell of ice with its oxygen atoms, and one of them with its four neighbours."""

import itertools

import numpy as np
from _f1_08 import NEAR, OXYGEN, SECOND, SUM, place

from chb.figlib import WIDE, elements, figure, models

VIEW = {"turn": 53, "tilt": 26, "at": (5.2, 0.9), "scale": 0.72, "flat": True}
INSIDE = [(1 / 3, 2 / 3, 0.4382), (2 / 3, 1 / 3, 0.5618), (2 / 3, 1 / 3, 0.9382)]


@figure("f1-08-ice-cell", size=(WIDE, 3.0), kind="molecule-3d",
        alt="A box with two edges that meet at 120 degrees and an upright third edge. An oxygen atom near the floor of the box is "
            "joined to four others: three a little lower and around it, one straight above it. Two of the lower ones are marked as "
            "the first and the second neighbour of the question. All four lines look about equally long.")
def ice_cell(c):
    c.fixed = 1.0
    parts = []

    def line(p, q, **kw):
        u, v = (models._place(place(w), **VIEW) for w in (p, q))
        parts.append(((u[1] + v[1]) / 2, lambda: c.segment(u[0], v[0], **kw)))

    for i in range(3):
        for rest in itertools.product((0, 1), repeat=2):
            p, q = list(rest), list(rest)
            p.insert(i, 0)
            q.insert(i, 1)
            n = 12                                         # short pieces, so that the balls cut the edges at the right place
            for k in range(n):
                a, b = (tuple(np.array(p) + (np.array(q) - np.array(p)) * t) for t in (k / n, (k + 1) / n))
                line(a, b, color="muted", width=0.9)
    for p in NEAR:
        line(OXYGEN, p, color=SUM, width=2.4)
    for p in [OXYGEN, *NEAR, *INSIDE[1:]]:
        at, z, f = models._place(place(p), **VIEW)
        parts.append((z + 0.4, lambda at=at, f=f: elements.atom(c, tuple(at), "O", 0.27 * f, "symbol")))
    for _, draw in sorted(parts, key=lambda t: t[0]):
        draw()
    for p, words, side, gap in ((NEAR[0], "the first", "below", 25), (NEAR[1], "the second", "left", 9)):
        c.text(tuple(models._place(place(p), **VIEW)[0]), words, pos=side, gap=gap, color=SECOND)
    mid = [models._place(place(p), **VIEW)[0] for p in ((0.5, 0, 1), (0, 0.25, 1), (1, 0, 0.5))]
    c.label(tuple(mid[0]), "a", pos="below right", gap=4)
    c.label(tuple(mid[1]), "b", pos="below", gap=4)
    c.label(tuple(mid[2]), "c", pos="right", gap=4)
