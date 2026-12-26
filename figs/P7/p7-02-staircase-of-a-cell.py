"""P7, Chapter 2, fig:sit-staircase-of-a-cell. The inner potential on the way through a cell at rest."""

from _p7 import STRUT, page
from _p7_02 import STAIRS, phases, stairs

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("p7-02-staircase-of-a-cell", size=(FULL, 2.6), kind="graph",
        alt="The inner potential through four parts: copper wire, zinc, water with ions, copper with its wire. It is flat in each part "
            "and jumps up at each of the three borders. A bracket at the right marks the distance from the first level to the last, "
            "1.10 volts, as the one height that a meter gives.")
def staircase(c):
    page(c, FULL, 2.6)
    x, base, k = (1.4, 3.6, 5.8, 8.6, 10.7), 1.55, 3.4
    phases(c, x, 1.0, 6.05, names=("copper wire", "zinc", "water with ions", "copper"))
    stairs(c, x, base, k)
    c.arrow((1.4, 1.0), (1.4, 6.35), width=0.5)
    c.label((1.3, 6.15), r"\varphi", pos="left")
    c.helper((10.7, base), (3.6, base))
    c.segment((10.7, base), (11.05, base), color="muted", width=0.5)
    c.segment((10.7, base + k * STAIRS[-1]), (11.05, base + k * STAIRS[-1]), color="muted", width=0.5)
    c.arrow((10.95, base), (10.95, base + k * STAIRS[-1]), width=0.9, both=True)
    c.text((11.1, base + 2.1), "1.10 V", pos="right", gap=1)
    c.text((11.1, base + 1.65), STRUT + "a meter", pos="right", gap=1)
    c.text((11.1, base + 1.2), STRUT + "gives this", pos="right", gap=1)
    for xb, level in ((x[1], 0.22), (x[2], 0.62), (x[3], 0.95)):
        c.circle((xb, base + k * level), 0.2, width=0.8, fill="white")
        c.text((xb, base + k * level), "?", size="footnotesize")
    c.text((2.5, base + 0.1), STRUT + "flat", pos="above", gap=1)
    c.text((4.7, base + k * STAIRS[1] + 0.1), STRUT + "flat", pos="above", gap=1)
    c.text((7.2, base + k * STAIRS[2] + 0.1), STRUT + "flat", pos="above", gap=1)
    c.text((9.65, base + k * STAIRS[3] + 0.05), STRUT + "flat", pos="above", gap=1)
