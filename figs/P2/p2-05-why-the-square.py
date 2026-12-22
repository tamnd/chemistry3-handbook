"""P2, Chapter 5, fig:far-why-the-square. Two ways to combine the pressures of the brown gas, for the five mixtures of the Natansons."""

import math

from _p2_05 import BACKWARD, NATANSON, pressures

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

ROWS = [(p, *pressures(p, a)) for p, a in NATANSON]
SIMPLE = [(p, no2 / n2o4) for p, n2o4, no2 in ROWS]
SQUARE = [(p, no2 ** 2 / n2o4) for p, n2o4, no2 in ROWS]
assert [f"{q:.1f}" for _p, q in SIMPLE] == ["26.6", "7.5", "4.5", "3.4", "1.9"]
assert [f"{q:.2f}" for _p, q in SQUARE] == ["0.91", "0.82", "0.89", "0.92", "0.85"]


@figure("p2-05-why-the-square", size=(WIDE, 2.4), aspect="auto", kind="graph",
        alt="Two rows of five points against the total pressure from 0 to 0.7 bar, on a scale with factors of ten. The simple ratio "
            "falls from 27 to 2. The square of the pressure of NO2 over the pressure of N2O4 stays on a level line near 0.88.")
def why_the_square(c):
    pl.plot_frame(c, 0, 0.7, -0.5, 1.6, x="p", y="", xunit="bar", xticks=(0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7), yticks=())
    for v in (1, 10):
        c.segment((0, math.log10(v)), (0.7, math.log10(v)), color="muted", width=0.4)
        c.text((0, math.log10(v)), str(v), pos="left", gap=5)
    mean = sum(q for _p, q in SQUARE) / 5
    c.segment((0, math.log10(mean)), (0.7, math.log10(mean)), color="accent", width=1.0, dash="dashed")
    c.path([(p, math.log10(q)) for p, q in SIMPLE], color=BACKWARD, width=0.9)
    for rows, col in ((SIMPLE, BACKWARD), (SQUARE, "accent")):
        for p, q in rows:
            c.point((p, math.log10(q)), r=2.8, color=col)
    c.label((0.27, 0.85), r"p(\mathrm{NO_2})\,/\,p(\mathrm{N_2O_4})", pos="right", gap=0, color=BACKWARD)
    c.label((0.27, -0.3), r"p(\mathrm{NO_2})^2\,/\,p(\mathrm{N_2O_4})", pos="right", gap=0, color="accent")
