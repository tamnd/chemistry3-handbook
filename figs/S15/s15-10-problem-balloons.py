"""S15, Chapter 10, fig:lit-problem-balloons. Four gases in four equal balloons."""

import math

from _s15 import TWO, page
from _s15_10 import MASS, words

from chb.figlib import FULL, figure, tint


@figure("s15-10-problem-balloons", size=(0.95 * FULL, 1.9), kind="drawing",
        alt="Four equal balloons with four gases and their molar masses in grams per mole: helium 4.003, neon 20.18, argon 39.95, krypton 83.80.")
def draw(c):
    page(c, 0.95 * FULL, 1.9)
    for x, g, m in ((1.8, "He", "4.003"), (4.9, "Ne", "20.18"), (8.0, "Ar", "39.95"), (11.1, "Kr", "83.80")):
        assert abs(float(m) - MASS[g]) < 1e-9
        c.path([(x + 1.0 * math.cos(math.radians(a)), 2.9 + 1.2 * math.sin(math.radians(a))) for a in range(0, 360, 6)], closed=True, width=1.1, fill=tint(TWO, 0.86))
        c.path([(x, 1.7), (x - 0.13, 1.5), (x + 0.13, 1.5)], closed=True, width=0.8, fill=tint(TWO, 0.6))
        words(c, x, 3.12, [g, m])
    words(c, 6.4, 0.85, "equal volume, temperature and pressure", color="mutedtext")
