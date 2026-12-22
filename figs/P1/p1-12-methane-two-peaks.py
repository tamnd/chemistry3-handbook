"""P1, Chapter 12, fig:mag-methane-two-peaks. The two groups of outer electrons in methane, and why four equal bonds give two."""

from _p1_12 import DOWN, UP, level

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

import numpy as np

UPPER, LOWER = 13.6, 22.9                 # eV, vertical ionization energies
ALONE = (3 * UPPER + LOWER) / 4
PUSH = (LOWER - UPPER) / 4
assert round(ALONE, 1) == 15.9 and round(PUSH, 1) == 2.3
assert round(ALONE - PUSH, 1) == UPPER and round(ALONE + 3 * PUSH, 1) == LOWER


@figure("p1-12-methane-two-peaks", size=(FULL, 2.7), kind="spectrum",
        alt="On the left the spectrum of methane against the energy that frees an electron: a broad group at 13.6 "
            "electronvolts, drawn for six electrons, and a narrower one at 22.9, drawn for two. On the right the levels: four "
            "equal bonds at 15.9 give three levels at 13.6 and one at 22.9.")
def two_peaks(c):
    f = ph.Frame(c, (0, 1.35), (25.5, 11), box=(0, 0, 4.6, 5.0))
    f.axes("", r"\text{energy to free an electron}", "", "eV", xticks=(), yticks=(12, 14, 16, 18, 20, 22, 24), grid=False)
    es = np.linspace(11.3, 25, 900)
    y = np.exp(-((es - UPPER) / 0.8) ** 2) + (0.8 / 0.6) / 3 * np.exp(-((es - LOWER) / 0.6) ** 2)
    c.path([f(a, e) for a, e in zip(y, es, strict=True)], color=DOWN, width=1.5)
    c.text(f(1.02, UPPER), "six electrons", pos="right", gap=4)
    c.text(f(0.47, LOWER), "two electrons", pos="right", gap=4)
    yy = lambda e: f(0, e)[1]
    for i in range(4):
        level(c, 7.35 + 0.52 * i - 0.78, yy(ALONE), 0.2, arrows="ud", size=0.42)
    c.text((7.35, yy(ALONE) - 0.3), "four equal bonds", pos="below", gap=2)
    for i in range(3):
        level(c, 11.0 + 0.62 * (i - 1), yy(UPPER), 0.25, UP, "ud", 0.42)
    level(c, 11.0, yy(LOWER), 0.25, DOWN, "ud", 0.42)
    for e in (UPPER, LOWER):
        c.segment((8.4, yy(ALONE)), (10.05 if e == UPPER else 10.7, yy(e)), color="muted", width=0.6, dash="dashed")
    c.label((11.95, yy(UPPER)), "13.6", pos="right", gap=2)
    c.label((11.95, yy(LOWER)), "22.9", pos="right", gap=2)
