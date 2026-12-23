"""A1, Chapter 2, fig:sep-opening. Salt goes into the sand with one turn of the spoon; the way back is a question."""

import numpy as np
from _a1_02 import SAND, STRUT, W, bed, box, cup, go, lines, page

from chb.figlib import FULL, figure

H = 2.15


def crystal(c, x, y, s=0.13):
    box(c, x - s / 2, y - s / 2, x + s / 2, y + s / 2, fill="white", color="#374151", width=0.7)


def heap(c, x, y, w, h):
    return lambda u, v: v >= y and v <= y + h * (1 - abs(u - x) / (w / 2))


@figure("a1-02-opening-salt-in-sand", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Left: a spoon with white cubes of salt above a cup of yellow sand. Middle: a cup in which the white cubes sit between the grains of sand. An arrow leads "
            "from left to middle, with the words ten seconds. An arrow with a question mark leads on to two separate heaps, one of sand and one of salt.")
def opening(c):
    page(c, FULL, H)
    c.segment((0.3, 0.75), (W - 0.3, 0.75), color="muted", width=1.0)
    rng = np.random.default_rng(3)
    for x, mixed in ((2.0, False), (6.55, True)):
        def inside(u, v, x=x):
            return abs(u - x) < 0.88 and v < 2.35
        bed(c, inside, (x - 0.82, 0.9, x + 0.9, 2.4), 0.11, 4)
        if mixed:
            for u, v in ((-0.6, 1.2), (-0.1, 1.0), (0.45, 1.35), (0.1, 1.62), (-0.45, 1.85), (0.62, 2.05), (0.2, 2.2), (-0.7, 2.25), (0.7, 0.98), (-0.25, 1.42)):
                crystal(c, x + u, v)
        cup(c, x, 0.78, w=2.15, h=2.2)
    c.path([(1.35, 3.95), (1.55, 3.68), (2.05, 3.62), (2.45, 3.75), (2.55, 3.95)], color="#6B7280", width=1.6, fill="#E5E7EB", closed=True, smooth=True)
    c.segment((2.5, 3.92), (4.0, 4.75), color="#6B7280", width=3.0)
    for u, v in zip(rng.uniform(1.55, 2.35, 16), rng.uniform(3.95, 4.18, 16), strict=True):
        crystal(c, u, v)
    for v in (3.4, 3.05, 2.75):
        crystal(c, 2.0 + 0.1 * (v - 3), v)
    go(c, (3.55, 1.9), (4.95, 1.9))
    c.text((4.25, 2.25), STRUT + "ten seconds", color="mutedtext")
    go(c, (8.05, 1.9), (9.45, 1.9), color="#BE123C", dash="dashed")
    c.text((8.75, 2.5), r"\Large\textbf{?}", color="#BE123C")
    bed(c, heap(c, 10.6, 0.88, 2.0, 1.15), (9.5, 0.89, 11.7, 2.1), 0.11, 8)
    for i, n in enumerate((8, 7, 5, 4, 2, 1)):
        for j in range(n):
            crystal(c, 12.55 + 0.145 * (j - (n - 1) / 2), 0.84 + 0.135 * i)
    lines(c, 2.0, 0.35, ("salt and sand",), color="mutedtext")
    lines(c, 6.55, 0.35, ("one grey-yellow powder",), color="mutedtext")
    lines(c, 10.6, 0.35, ("sand",), color="mutedtext")
    lines(c, 12.55, 0.35, ("\\emph{all} the salt",), color="mutedtext")
    assert SAND
