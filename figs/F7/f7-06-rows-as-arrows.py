"""F7, Chapter 6, fig:chr-arrows. The three rows of the table of ammonia as arrows in a space with one axis for each class."""

import math

import numpy as np
from _f7 import MIRROR, TURN, _spot, page
from _f7_06 import HEAD, INVERSION, ROWS, move, row

from chb.figlib import WIDE, figure

VIEW = (-66, 24, 1.3, (5.2, 3.9))
COLOURS = {"A1": TURN, "A2": MIRROR, "E": INVERSION}


@figure("f7-06-rows-as-arrows", size=(WIDE, 3.2), kind="drawing",
        alt="Three axes in space with the names of the classes E, 2 C3 and 3 sigma v. Three arrows of the same length start at their crossing: A1 with 1, 1.41, 1.73, A2 with 1, 1.41, minus 1.73, and E with 2, minus 1.41, 0. Small squares show that each pair stands at a right angle.")
def arrows(c):
    page(c, WIDE, 3.2)
    size = [math.sqrt(k) for k, _ in HEAD["C3v"]]
    tips = {r: np.array([a * s for a, s in zip(v, size, strict=True)]) for r, v in ROWS["C3v"].items()}

    def at(p):
        return _spot((p[0], p[2], p[1]), *VIEW)[0]

    for k, (many, n) in enumerate(HEAD["C3v"]):
        way = np.eye(3)[k]
        c.arrow(at(-0.7 * way), at(2.45 * way), color="muted", width=1.0)
        p = at(2.85 * way)
        c.label((p[0], p[1]), move(n, many), pos="center", color="mutedtext")
    names = list(tips)
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            u, w = (0.28 * tips[n] / np.linalg.norm(tips[n]) for n in (a, b))
            c.path([at(u), at(u + w), at(w)], color="muted", width=0.8)
            assert abs(tips[a] @ tips[b]) < 1e-9
    for n, p in tips.items():
        foot = np.array([p[0], p[1], 0])
        if abs(p[2]) > 0:
            c.segment(at(p), at(foot), color="muted", width=0.8, dash="dotted")
        c.arrow(at((0, 0, 0)), at(p), color=COLOURS[n], width=2.6)
        q = at(1.14 * p)
        c.label(q, row(n), pos="center", color=COLOURS[n])
        assert abs(np.linalg.norm(p) - math.sqrt(6)) < 1e-9
