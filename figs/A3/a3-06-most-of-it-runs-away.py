"""A3, Chapter 6, fig:flm-runs-away. Of a hundred drops of the spray five reach the flame."""

import random

from _a3 import ANALYTE, page, tint
from _a3_06 import GLASS, STEEL, burner, flame, words

from chb.figlib import FULL, figure

H = 2.6
SMALL, LARGE = 5, 95


def places():
    """95 places for large drops in the lower part of the chamber, always the same ones."""
    rnd, out = random.Random(6), []
    while len(out) < LARGE:
        x, y = rnd.uniform(2.9, 8.3), rnd.uniform(1.55, 3.35)
        if y < 1.75 + 0.62 * (x - 2.9) / 5.4 + 1.1 and all((x - a) ** 2 + (y - b) ** 2 > 0.034 for a, b in out):
            out.append((x, y))
    return out


@figure("a3-06-most-of-it-runs-away", size=(FULL, H), kind="particles",
        alt="A chamber with a spray of drops from the left. Ninety-five large drops fall to the bottom and run into a drain. Five small ones follow the gas round a corner to the flame.")
def spray(c):
    page(c, FULL, H)
    c.polygon([(2.4, 1.35), (8.6, 1.35), (8.6, 2.9), (10.25, 2.9), (10.25, 3.6), (2.4, 3.6)], fill=tint(GLASS, 0.6), color=STEEL, width=1.2)
    c.polygon([(5.2, 1.35), (5.7, 1.35), (5.7, 0.55), (5.2, 0.55)], fill=tint(GLASS, 0.6), color=STEEL, width=1.2)
    c.polygon([(0.9, 2.35), (2.4, 2.35), (2.4, 2.65), (0.9, 2.65)], fill=tint(STEEL, 0.6), color=STEEL, width=1.0)
    burner(c, 10.6, 3.6, 0.7, 0.7)
    flame(c, 10.6, 3.6, 1.5, 2.5)
    for x, y in places():
        c.circle((x, y), 0.085, n=14, fill=tint(ANALYTE, 0.55), color=ANALYTE, width=0.5)
    for x, y in ((8.9, 3.3), (9.4, 3.2), (9.9, 3.3), (10.5, 3.15), (10.6, 4.4)):
        c.circle((x, y), 0.05, n=12, fill=ANALYTE, color=ANALYTE, width=0.4)
    c.arrow((5.45, 1.1), (5.45, 0.45), color=ANALYTE, width=1.5)
    words(c, 0.5, 3.4, "the sample", "is sprayed", pos="right")
    words(c, 5.95, 0.75, f"{LARGE} drops into the drain", pos="right", color=ANALYTE)
    words(c, 11.75, 4.75, f"{SMALL} drops", "in the flame", pos="right", color=ANALYTE)
    words(c, 5.5, 4.0, "the gas flows to the flame", color="mutedtext")
    c.arrow((3.4, 3.75), (8.2, 3.75), color="muted", width=0.9)
