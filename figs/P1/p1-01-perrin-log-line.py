"""P1, Chapter 1, fig:ato-perrin-log-line. Perrin's four numbers on a scale of equal factors, with the fitted line."""

import math

from _p1_01 import COLUMN, GRAIN, KB, MARK, NA

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

Y = [y for y, _ in COLUMN]
L = [math.log2(n / 100) for _, n in COLUMN]
FIT = ph.linear_fit(Y, L)
HALF = -1 / FIT.slope                                                                   # um
assert f"{HALF:.1f}" == "29.3" and f"{FIT.slope * math.log(2):.4f}" == "-0.0236"
MASS = 4 / 3 * math.pi * 0.212e-6 ** 3 * 206.7                                          # kg, less the water
FOUND = KB * NA * 293.15 * math.log(2) / (MASS * 9.81 * HALF * 1e-6)
assert f"{FOUND / 1e23:.1f}" == "7.1" and round(100 * (FOUND / NA - 1)) == 18


@figure("p1-01-perrin-log-line", size=(WIDE, 2.9), aspect="auto", kind="graph",
        alt="A graph with the height from 0 to 100 micrometres and the number of grains on a scale where each step down is "
            "a half: 100, 50, 25, 12.5. Four points lie on a falling straight line. Two dashed lines show that the "
            "number halves in 29.3 micrometres. A steeper thin line is for grains with a radius ten percent larger.")
def log_line(c):
    f = ph.Frame(c, (0, 100), (-4, 0.25))
    f.axes("y", "N", "µm", "", xticks=range(0, 101, 20), yticks=(0, -1, -2, -3, -4),
           yticklabels=["100", "50", "25", "12.5", "6.25"], over=(4, 0.25))
    a, b = FIT.intercept, FIT.slope
    c.path([(0, a), (100, a + 100 * b)], color="accent", width=1.4)
    steep = b * 1.1 ** 3
    c.path([(0, a), ((-4 - a) / steep, -4)], color="muted", width=0.9, dash="dashed")
    c.text((66, -3.62), "radius 10 percent larger", pos="left", color="muted")
    for y, n in zip(Y, L, strict=True):
        c.point((y, n), r=2.6, color=GRAIN)
    y1 = (-1 - a) / b
    c.path([(y1, -1), (y1 + HALF, -1), (y1 + HALF, -2)], color=MARK, width=1.0)
    c.text((y1 + HALF / 2, -0.8), "29.3 µm", color=MARK)
    c.text((y1 + HALF + 2, -1.5), "half", pos="right", color=MARK)
