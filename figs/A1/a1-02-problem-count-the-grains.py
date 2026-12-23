"""A1, Chapter 2, fig:sep-grains. Twenty units in grains, before and after the acid: 15 in the liquid, 2 in the film, 3 in a closed core."""

import numpy as np
from _a1_02 import PAPER, STRUT, WATER, box, dot, go, grain, lines, page, tint

from chb.figlib import FULL, figure

H = 2.75
LIQUID, FILM, CORE = 15, 2, 3
assert LIQUID + FILM + CORE == 20
PLACES = ((1.15, 4.0), (2.95, 4.35), (4.7, 3.95), (2.2, 2.4), (4.1, 2.25))
INNER = ((-0.32, 0.2), (0.32, 0.25), (0.0, -0.3), (0.35, -0.3))


@figure("a1-02-problem-count-the-grains", size=(FULL, H), aspect="auto", kind="particles",
        alt="Left, before: five grains with four blue dots in each, twenty in all. Right, after the acid: on a paper filter lie four small grains without dots and one large grain with three dots "
            "inside. Two dots sit in the film between the grains, and fifteen swim in the liquid below the paper.")
def grains(c):
    page(c, FULL, H)
    rng = np.random.default_rng(6)
    for x, y in PLACES:
        grain(c, x, y, 0.82, rng, width=1.0)
        for u, v in INNER:
            dot(c, x + u, y + v)
    c.text((2.95, 5.75), STRUT + "\\textbf{before}")
    c.text((9.9, 6.5), STRUT + "\\textbf{after the acid}")
    go(c, (5.85, 3.2), (6.95, 3.2))
    c.text((6.4, 3.55), STRUT + "acid", color="mutedtext")
    a, b = 7.4, 12.4
    box(c, a, 3.75, b, 5.6, fill=tint("#1D4ED8", 0.86), color=None)
    grain(c, 9.9, 4.68, 0.82, rng, width=1.0)
    for u, v in INNER[:CORE]:
        dot(c, 9.9 + u, 4.68 + v)
    for x, y, r in ((7.95, 4.3, 0.42), (8.65, 4.95, 0.3), (11.2, 4.9, 0.32), (11.9, 4.3, 0.42)):
        grain(c, x, y, r, rng, width=0.9)
    for x, y in ((8.6, 4.15), (11.2, 4.2)):
        dot(c, x, y)
    c.segment((a - 0.1, 3.68), (b + 0.1, 3.68), color=PAPER, width=3.4, dash="dashed")
    box(c, a, 0.95, b, 3.0, fill=WATER, color="#5B86B8", width=1.0)
    for k in range(LIQUID):
        dot(c, a + 0.55 + 0.97 * (k % 5) + 0.12 * (k // 5), 1.4 + 0.58 * (k // 5) + 0.08 * (-1) ** k)
    c.text((a, 5.95), STRUT + "wet grains on the paper", pos="right", color="mutedtext")
    lines(c, 9.9, 0.45, ("the liquid that ran through",), color="mutedtext")
    c.text((2.95, 0.45), STRUT + "five grains", color="mutedtext")
