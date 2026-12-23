"""A1, Chapter 2, fig:sep-added. The added analyte lies on the outside of a grain, the native one inside; a short wash takes only the first."""

import numpy as np
from _a1_02 import STRUT, TITRANT, WATER, box, cup, dot, go, grain, lines, page

from chb.figlib import FULL, figure

H = 2.3
NATIVE, ADDED, OUT = 8, 8, 1


@figure("a1-02-added-is-not-grown", size=(FULL, H), aspect="auto", kind="particles",
        alt="Left: a grain with eight full dots inside and eight rings on its outside. Middle: after a short wash the grain still has seven of its full dots and no ring. Right: a cup with all "
            "eight rings and one full dot. Below: 8 of 8 rings came back, and 1 of 8 dots.")
def grown(c):
    page(c, FULL, H)
    inside = [(0, 0), (0.45, 0.2), (-0.45, 0.25), (0.1, 0.55), (-0.15, -0.5), (0.45, -0.35), (-0.5, -0.25), (0.75, 0.0)]
    assert len(inside) == NATIVE
    for x, late in ((2.1, False), (6.7, True)):
        if late:
            box(c, x - 1.75, 1.25, x + 1.75, 4.95, fill=WATER, color=None)
        grain(c, x, 3.1, 1.25, np.random.default_rng(7), width=1.1)
        for k, (u, v) in enumerate(inside):
            if not (late and k == NATIVE - 1):
                dot(c, x + 1.1 * u, 3.1 + 1.1 * v)
        if not late:
            for k in range(ADDED):
                t = 2 * np.pi * (k + 0.5) / ADDED
                dot(c, x + 1.36 * np.cos(t), 3.1 + 1.36 * np.sin(t), ring=True)
    go(c, (3.85, 3.1), (4.75, 3.1))
    go(c, (8.65, 3.1), (9.75, 3.1))
    c.text((4.3, 3.45), STRUT + "wash", color="mutedtext")
    c.text((9.2, 3.45), STRUT + "filter", color="mutedtext")
    cup(c, 11.4, 1.35, w=2.8, h=2.8, level=0.8, colour=WATER)
    for k in range(ADDED):
        dot(c, 10.6 + 0.52 * (k % 4), 1.85 + 0.6 * (k // 4), ring=True)
    dot(c, 11.4, 3.1)
    lines(c, 2.1, 0.6, ("grown: inside", "added: outside"), color="mutedtext")
    lines(c, 6.7, 0.6, ("seven of the grain's own", "stay where they were"), color="mutedtext")
    lines(c, 11.4, 0.6, ("8 of 8 added,", f"{OUT} of {NATIVE} grown"), color=TITRANT)
