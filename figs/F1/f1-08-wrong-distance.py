"""F1, Chapter 8, fig:vec-wrong-distance. The two steps to each neighbour, on the leaning floor and as Pythagoras takes them."""

import math

import numpy as np
from _f1_08 import EDGE_A, FIRST, SECOND, SUM, TURNED, atom

from chb.figlib import FULL, figure


@figure("f1-08-wrong-distance", size=(FULL, 2.7), panels=2, kind="drawing",
        alt="Two pairs of steps. For the first neighbour the steps on the floor point more or less the same way. The true way is 2.60 "
            "angstrom, longer than the 2.12 of a right angle. For the second neighbour the steps point against each other. The true way "
            "is again 2.60, shorter than the 3.36 of a right angle.")
def wrong_distance(left, right):
    k = 1.15
    for c, x, y, wrong, words in ((left, 1 / 3, -1 / 3, "2.12", "the first neighbour"), (right, -2 / 3, -1 / 3, "3.36", "the second neighbour")):
        c.fixed = 1.0
        a, b = k * EDGE_A * np.array([1.0, 0.0]), k * EDGE_A * TURNED
        p, q = x * a, x * a + y * b
        r = p + np.array([0.0, y * k * EDGE_A])            # where a right angle would lead
        assert f"{math.hypot(*q) / k:.2f}" == "2.60" and f"{math.hypot(*r) / k:.2f}" == wrong
        c.segment((0, 0), tuple(r), color="muted", width=1.0, dash="dashed")
        c.segment(tuple(p), tuple(r), color="muted", width=1.0, dash="dashed")
        c.arrow((0, 0), tuple(p), color=FIRST, width=2.0)
        c.arrow(tuple(p), tuple(q), color=SECOND, width=2.0)
        c.segment((0, 0), tuple(q), color=SUM, width=2.4)
        atom(c, (0, 0), "O", 0.26)
        atom(c, q, "O", 0.26)
        side = 1 if x > 0 else -1
        c.label(tuple(p / 2), r"\tfrac13 a" if x > 0 else r"-\tfrac23 a", pos="above", gap=5, color=FIRST)
        c.label(tuple(p + 0.5 * (q - p)), r"-\tfrac13 b", pos="right" if side > 0 else "left", gap=15, color=SECOND)
        c.text(tuple(q), "2.60", pos="right" if side > 0 else "below", gap=11, color=SUM)
        c.text(tuple(r), wrong, pos="below", gap=5, color="muted")
        c.view(*((-1.0, 3.9) if x > 0 else (-4.5, 0.6)), -2.4, 0.85)
        c.caption = words
