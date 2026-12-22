"""P2, Chapter 5, fig:far-alpha-against-pressure. The split part of N2O4 against the pressure at two temperatures."""

import math

from _p2_05 import BACKWARD, K_SPLIT, NATANSON, alpha

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

WARM = 0.88                                            # the mean of the five measurements at 49.7 °C


@figure("p2-05-alpha-against-pressure", size=(WIDE, 2.6), aspect="auto", kind="graph",
        alt="The split part from 0 to 1 against the pressure from 0.01 to 10 bar on a log scale. At 25 degrees Celsius the curve "
            "falls from 0.89 to 0.06 and is at 0.19 at 1 bar. At 49.7 degrees it lies higher, and five measured points between "
            "0.04 and 0.66 bar lie on it.")
def alpha_against_pressure(c):
    pl.plot_frame(c, -2, 1, 0, 1, x="p", y="", xunit="bar", xticks=(), yticks=(0, 0.2, 0.4, 0.6, 0.8, 1))
    for e, w in ((-2, "0.01"), (-1, "0.1"), (0, "1"), (1, "10")):
        c.tick((e, 0), (0, 1), 4)
        c.text((e, 0), w, pos="below", gap=5)
    xs = [-2 + 3 * i / 150 for i in range(151)]
    c.curve([(x, alpha(K_SPLIT, 10 ** x)) for x in xs], color="accent")
    c.curve([(x, alpha(WARM, 10 ** x)) for x in xs], color=BACKWARD)
    for p, a in NATANSON:
        c.point((math.log10(p), a), r=2.3)
    c.point((0, alpha(K_SPLIT, 1)), r=2.6, color="accent")
    c.text((0, 0.19), "0.19", pos="above right", gap=3, color="accent")
    c.text((0.03, 0.47), "49.7 °C", pos="right", gap=0, color=BACKWARD)
    c.text((-1.5, 0.60), "25 °C", pos="left", gap=0, color="accent")
    c.text((-2, 1), "part split", pos="above", gap=14)
