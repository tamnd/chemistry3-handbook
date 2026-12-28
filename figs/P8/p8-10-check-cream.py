"""P8, Chapter 10, fig:stl-check-cream. Raw milk after one night."""

import math
import random

from _p8_10 import GRAIN, OIL, STRUT, WATER, crowd, grains, page, tint, vessel

from chb.figlib import figure


@figure("p8-10-check-cream", size=(5.3, 3.0), kind="drawing",
     alt="A glass of raw milk. Large yellow drops crowd at the top, small grey balls are everywhere, and tiny dots between them are milk sugar.")
def check_cream(c):
    page(c, 5.3, 3.0)
    rng = random.Random(12)
    vessel(c, 1.6, 0.6, 4.8, 6.2, 5.6, WATER, 0.9)
    fat = crowd(rng, 26, 1.95, 6.05, 4.75, 5.95, apart=0.5) if False else crowd(rng, 18, 1.95, 6.05, 4.8, 5.9, apart=0.44) + crowd(rng, 3, 2.0, 6.0, 1.2, 4.3, apart=1.0)
    for x, y in fat:
        c.circle((x, y), 0.2, fill=tint(OIL, 0.45), color=OIL, width=0.9)
    small = [q for q in crowd(rng, 80, 1.75, 6.25, 0.75, 6.0, apart=0.3) if all(math.hypot(q[0] - f[0], q[1] - f[1]) > 0.32 for f in fat)]
    grains(c, small, 0.08)
    for x, y in crowd(rng, 170, 1.7, 6.3, 0.7, 6.1, apart=0.12):
        c.circle((x, y), 0.018, fill="ink", color="ink", width=0.2)
    for y, r, col, n, m in ((5.2, 0.2, OIL, "drop of fat", "2 to 4 µm, less dense than water"), (3.6, 0.08, GRAIN, "ball of casein", "0.1 µm, denser than water"), (2.0, 0.02, "ink", "molecule of milk sugar", "1 nm, dissolved")):
        c.circle((7.3, y), r, fill=tint(col, 0.45) if col != "ink" else "ink", color=col, width=0.9)
        c.text((7.7, y), STRUT + n, pos="right", gap=0)
        c.text((7.7, y - 0.42), STRUT + m, pos="right", gap=0, size="small", color="mutedtext")
