"""F1, Chapter 8, fig:vec-leaning-axes. The shares 1/3 and 2/3 on square axes and on the axes of ice."""

import math

import numpy as np
from _f1_08 import EDGE_A, FIRST, SECOND, SUM, TURNED, atom

from chb.figlib import FULL, figure, tint


@figure("f1-08-leaning-axes", size=(FULL, 2.5), panels=2, kind="drawing",
        alt="Left: a square floor. One third of the edge a to the right and two thirds of the edge b up lead to an atom, 3.36 angstrom "
            "from the corner. Right: a floor whose edges meet at 120 degrees. The same shares lead to an atom straight above the corner, 2.60 away.")
def leaning_axes(left, right):
    k = 0.84
    for c, up, words in ((left, np.array([0.0, 1.0]), "square axes"), (right, TURNED, "the axes of ice, 120°")):
        c.fixed = 1.0
        a, b = k * EDGE_A * np.array([1.0, 0.0]), k * EDGE_A * up
        o = np.zeros(2)
        c.polygon([tuple(p) for p in (o, a, a + b, b)], fill=tint("#6B7280", 0.88), color="muted", width=0.8)
        for t in (1 / 3, 2 / 3):
            c.segment(tuple(t * a), tuple(t * a + b), color="light", width=0.8)
            c.segment(tuple(t * b), tuple(t * b + a), color="light", width=0.8)
        end = a / 3 + 2 * b / 3
        c.arrow((0, 0), tuple(a / 3), color=FIRST, width=2.0)
        c.arrow(tuple(a / 3), tuple(end), color=SECOND, width=2.0)
        c.segment((0, 0), tuple(end), color=SUM, width=1.3, dash="dashed")
        far = math.hypot(*end) / k
        assert f"{far:.2f}" == ("3.36" if c is left else "2.60")
        atom(c, end, "O", 0.27)
        c.label(tuple(a / 6), r"\tfrac13 a", pos="below", gap=5, color=FIRST)
        c.label(tuple(a / 3 + b / 3), r"\tfrac23 b", pos="right", gap=7, color=SECOND)
        c.text(tuple(0.72 * end), f"{far:.2f}", pos="left", gap=3, color=SUM)
        c.label(tuple(a), r"a", pos="below", gap=5)
        c.label(tuple(b), r"b", pos="left", gap=6)
        c.view(*((-0.9, 4.9) if c is left else (-2.3, 4.05)), -0.65, 4.1)
        c.caption = words
