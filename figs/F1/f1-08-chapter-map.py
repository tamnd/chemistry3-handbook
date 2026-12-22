"""F1, Chapter 8, fig:vec-chapter-map. Four questions to a list of coordinates, with the tool and what to watch."""

import math

import numpy as np
from _f1_08 import FIRST, SECOND, SUM, atom, floor

from chb.figlib import FULL, figure

WORDS = (("which angle?", "a·b, a number", "Do both start at", "the middle?"),
         ("which plane?", "a×b, an arrow", "Which one", "comes first?"),
         ("which axes?", "three more terms", "Is an angle", "not 90°?"),
         ("left or right?", "a·(b×c), a sign", "Are the atoms", "in one order?"))


@figure("f1-08-chapter-map", size=(FULL, 2.45), panels=4, kind="drawing",
        alt="Four small pictures. A bent molecule with two bond arrows: which angle? The product a dot b is a number. Two arrows with an upright "
            "third one: which plane? The product a cross b is an arrow. A slanting cell: which axes? Three more terms. "
            "A shape and its mirror image: left or right? The sign of the triple product tells it.")
def chapter_map(length, plane, axes, mirror):
    panels = (length, plane, axes, mirror)
    for c, (head, tool, first, second) in zip(panels, WORDS, strict=True):
        c.fixed = 1.0
        c.view(-1.45, 1.45, -2.75, 2.35)
        c.text((0, 2.1), head, pos="center")
        c.text((0, -1.15), tool, pos="center", color=SUM)
        c.text((0, -1.8), first, pos="center")
        c.text((0, -2.35), second, pos="center")

    c, half = length, math.radians(52.2)
    ends = [np.array([s * 1.35 * math.sin(half), 0.85 - 1.35 * math.cos(half)]) for s in (-1, 1)]
    for q, colour in zip(ends, (FIRST, SECOND), strict=True):
        c.arrow((0, 0.85), tuple(q), color=colour, width=2.0)
    c.path([(0.5 * math.sin(t), 0.85 - 0.5 * math.cos(t)) for t in np.linspace(-half, half, 30)], color="ink", width=0.9)
    atom(c, (0, 0.95), "O", 0.27)

    c = plane
    c.polygon([(-1.2, -0.25), (0.2, -0.55), (1.3, 0.15), (-0.1, 0.45)], fill="light", color="none")
    o = (-0.4, -0.05)
    c.arrow(o, (0.45, -0.3), color=FIRST, width=2.0)
    c.arrow(o, (0.45, 0.2), color=SECOND, width=2.0)
    c.arrow(o, (-0.4, 1.45), color=SUM, width=2.0)

    c, k = axes, 0.36
    shift = np.array([-0.35, -0.55])
    a, b, d = (shift + k * floor(*p) for p in ((0, 0), (1, 0), (0, 1)))
    for i in range(1, 3):
        for p, q in (((i / 3, 0), (i / 3, 1)), ((0, i / 3), (1, i / 3))):
            c.segment(tuple(shift + k * floor(*p)), tuple(shift + k * floor(*q)), color="light", width=0.8)
    c.polygon([tuple(p) for p in (a, b, shift + k * floor(1, 1), d)], fill="none", color="muted", width=0.9)
    c.arrow(tuple(a), tuple(b), color=FIRST, width=2.0)
    c.arrow(tuple(a), tuple(d), color=SECOND, width=2.0)
    c.point(tuple(shift + k * floor(1 / 3, 2 / 3)), r=3.2, color=SUM)

    c = mirror
    c.segment((0, -0.7), (0, 1.55), color="muted", width=1.0, dash="dashed")
    for s in (-1, 1):
        m = np.array([s * 0.75, 0.35])
        for (x, y), colour in zip(((0, 0.85), (0.6, -0.35), (-0.52, -0.45)), (FIRST, SECOND, SUM), strict=True):
            c.arrow(tuple(m), tuple(m + (s * x, y)), color=colour, width=2.0)
