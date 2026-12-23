"""P4, Chapter 1, fig:rat-coefficient-divider. The still picture of interactive/coefficient-divider: slope, number, quotient."""

import math

from _p4_01 import FORMED, FORWARD, FULL, K26, KPA, START, card, frame, page, tint

from chb.figlib import figure

P0 = START * KPA
RATE = 0.0900 * P0                                     # kPa/min


@figure("p4-01-coefficient-divider", size=(FULL, 2.0), kind="graph",
        alt="Left, the pressure of NO2 against time with its slope at the start, 7.95 kilopascals per minute. Right, two cards. "
            "For the equation with 2 in front of NO2 the slope is divided by 2 and gives 3.98. For the equation with 4 in front "
            "of NO2 the same slope is divided by 4 and gives 1.99.")
def divider(c):
    page(c, FULL, 2.0)
    f = frame(c, (0, 20), (0, 80), (0.85, 0.85, 5.3, 4.3))
    f.axes("t", "p", "min", "kPa", xticks=range(0, 21, 5), yticks=range(0, 81, 20), over=0.3)
    f.curve(lambda t: 2 * P0 * (1 - math.exp(-K26 * t)), 0, 20, color=FORMED)
    c.segment(f(0, 0), f(9, 18 * RATE), width=1.1)
    c.label(f(15, 2 * P0 * (1 - math.exp(-K26 * 15))), r"\mathrm{NO_2}", pos="below", color=FORMED, gap=6)
    c.label(f(8.9, 17.8 * RATE), "7.95", pos="right", gap=5)
    for y, eq, nu in ((3.35, r"\mathrm{N_2O_5 \longrightarrow 2\,NO_2 + \frac{1}{2}\,O_2}", 2),
                      (0.95, r"\mathrm{2\,N_2O_5 \longrightarrow 4\,NO_2 + O_2}", 4)):
        card(c, 7.3, y - 0.8, 13.4, y + 1.3, FORWARD, tint(FORWARD, 0.93))
        c.label((10.35, y + 0.75), eq, pos="center")
        c.label((10.35, y - 0.25), rf"\frac{{7.95}}{{{nu}}} = {2 * RATE / nu:.2f}\ \mathrm{{kPa/min}}", pos="center", color=FORWARD)
