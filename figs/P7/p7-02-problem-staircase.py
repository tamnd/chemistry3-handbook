"""P7, Chapter 2, fig:sit-problem-staircase. A staircase with one step left out."""

from _p7 import STRUT, page
from _p7_02 import phases, stairs

from chb.figlib import FULL, figure

COLOURS = "real"
W = 0.95 * FULL
LEVELS = (0.0, 0.50, 0.92, 1.10)                    # V, invented inside
assert round(LEVELS[3] - LEVELS[2], 2) == 0.18


@figure("p7-02-problem-staircase", size=(W, 2.5), kind="graph",
        alt="The potential through a cell: copper wire at 0, zinc at 0.50 volts, water at 0.92 volts. The step from water to copper is left "
            "out and has a question mark. A meter between the two ends says 1.10 volts.")
def problem(c):
    page(c, W, 2.5)
    x, base, k = (1.2, 3.2, 5.6, 8.4, 10.6), 1.45, 3.2
    phases(c, x, 1.0, 5.6, names=("copper wire", "zinc", "water", "copper"))
    stairs(c, x[:4], base, k, LEVELS[:3])
    c.arrow((x[0], 1.0), (x[0], 5.9), width=0.5)
    c.label((1.1, 5.7), r"\varphi", pos="left")
    for i, words in enumerate(("0", "0.50 V", "0.92 V")):
        c.text(((x[i] + x[i + 1]) / 2, base + k * LEVELS[i]), words, pos="above", gap=3)
    c.segment((x[3], base + k * LEVELS[2] - 0.3), (x[3], base + k * LEVELS[2] + 0.3), color="muted", width=0.6)
    c.text((x[3] + 0.15, base + k * LEVELS[2]), "?", pos="right", gap=1)
    c.text(((x[3] + x[4]) / 2, 2.9), STRUT + "the meter says")
    c.text(((x[3] + x[4]) / 2, 2.4), "1.10 V")
