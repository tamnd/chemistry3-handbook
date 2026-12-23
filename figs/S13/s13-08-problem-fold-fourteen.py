"""S13, Chapter 8, fig:men-problem-fold-fourteen. A strip of fourteen cards with the number of chlorine atoms only: boron to calcium."""

import re

from _s13 import page
from _s13_08 import CHLORIDE, LINE

from chb.figlib import FULL, figure

STRIP = [int((re.search(r"Cl(\d)", CHLORIDE[s]) or [0, 1])[1]) if s != "Cl" else 1 for s in LINE[2:]]
assert STRIP == [3, 4, 3, 2, 1, 1, 2, 3, 4, 3, 2, 1, 1, 2]


@figure("s13-08-problem-fold-fourteen", size=(FULL, 1.0), kind="drawing",
        alt="A strip of fourteen cards with the numbers " + ", ".join(map(str, STRIP)) + ". The left end is torn. An arrow says: the mass grows.")
def strip(c):
    page(c, FULL, 1.0)
    w, x0, y = 0.88, 0.55, 1.0
    for k, n in enumerate(STRIP):
        x = x0 + w * k
        c.path([(x, y), (x + w, y), (x + w, y + 1.1), (x, y + 1.1)], closed=True, color="ink", width=0.8, fill="#FFFDF5")
        c.label((x + w / 2, y + 0.55), str(n), pos="center", size="large")
    c.path([(x0, y - 0.06), (x0 - 0.16, y + 0.25), (x0 + 0.05, y + 0.5), (x0 - 0.18, y + 0.8), (x0, y + 1.16)], color="#BE123C", width=1.8)
    c.arrow((x0, 0.5), (8.6, 0.5), color="muted", width=1.0)
    c.text((8.8, 0.5), "the mass grows", pos="right", gap=0, size="footnotesize")
