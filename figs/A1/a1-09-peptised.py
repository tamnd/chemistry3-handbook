"""A1, Chapter 9, fig:grv-peptised. A clot of charged grains with many ions around it, and the same grains in pure water."""

import math

import numpy as np
from _a1_09 import MATRIX, RIM, STRUT, TITRANT, W, box, go, ion, lines, page

from chb.figlib import FULL, figure

H = 2.65
R = 0.44


def charged(c, x, y, turn):
    """A grain with silver ions on its surface: a white square with six plus signs."""
    c.circle((x, y), R, n=40, fill="white", color=RIM, width=1.2)
    for k in range(6):
        t = turn + k * math.pi / 3
        ion(c, x + 0.72 * R * math.cos(t), y + 0.72 * R * math.sin(t), "+", TITRANT, 0.09)


@figure("a1-09-peptised", size=(FULL, H), aspect="auto", kind="particles",
        alt="Two pictures. (a) Seven grains, each with six plus signs on its surface, touch each other in a clot, and many minus and plus ions stand around them. (b) In pure water nearly all of these ions are "
            "gone, and the seven grains have moved apart, with arrows away from each other.")
def clots(c):
    page(c, FULL, H)
    s, rng = W / 2, np.random.default_rng(8)
    for i in (0, 1):
        box(c, i * s + 0.15, 1.2, (i + 1) * s - 0.15, 5.65, fill="#EFF6FF")
        mx, my = (i + 0.5) * s, 3.42
        far = 2.02 * R if i == 0 else 1.62
        at = [(mx, my)] + [(mx + far * (1.35 if i else 1) * math.cos(k * math.pi / 3), my + far * math.sin(k * math.pi / 3)) for k in range(6)]
        for k, (x, y) in enumerate(at):
            charged(c, x, y, 0.4 * k)
        placed, want = [], 46 if i == 0 else 6
        for _ in range(60000):
            x, y = rng.uniform(i * s + 0.35, (i + 1) * s - 0.35), rng.uniform(1.4, 5.45)
            if all(math.hypot(x - p, y - q) > R + 0.14 for p, q in at) and all(math.hypot(x - p, y - q) > 0.42 for p, q in placed):
                minus = len(placed) % 3 != 2 or i == 1
                ion(c, x, y, "-" if minus else "+", MATRIX, 0.1)
                placed.append((x, y))
            if len(placed) == want:
                break
        assert len(placed) == want
        if i == 1:
            for x, y in at[1:]:
                u, v = (x - mx), (y - my)
                d = math.hypot(u, v)
                go(c, (x + u / d * (R + 0.05), y + v / d * (R + 0.05)), (x + u / d * (R + 0.45), y + v / d * (R + 0.45)), color=TITRANT, width=1.3)
    c.text((0.5 * s, 6.1), STRUT + "\\textbf{(a) many ions in the water}")
    c.text((1.5 * s, 6.1), STRUT + "\\textbf{(b) washed with pure water}")
    lines(c, 0.5 * s, 0.6, ("the charges are hidden,", "the grains hold together"), color="mutedtext")
    lines(c, 1.5 * s, 0.6, ("the grains feel each other,", "and the clot falls apart"), color="mutedtext")
