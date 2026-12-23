"""A1, Chapter 8, fig:rdx-lab-points. The eight points of the table, the straight line through the first and the last, and a smooth curve."""

import numpy as np
from _a1_08 import ANALYTE, STRUT, WRONG, graph, oxygen, page, smooth

from chb.figlib import FULL, figure

H = 2.6
DATA = [(t, most) for t, _, most in oxygen() if t <= 35 and t % 5 == 0]
FALL = (DATA[0][1] - DATA[-1][1]) / 35
assert len(DATA) == 8 and f"{FALL:.3f}" == "0.219" and round(DATA[0][1] / FALL) == 67


@figure("a1-08-data-lab-points", size=(FULL, H), aspect="auto", kind="graph",
        alt="Eight points of oxygen against temperature from 0 to 35 degrees Celsius. A smooth curve goes through all of them. A dashed straight line through "
            "the first and the last point runs above the others and reaches zero at 67 degrees.")
def points(c):
    page(c, FULL, H)
    f = graph(c, (0, 72), (0, 16), (1.2, 1.15, 12.9, 5.7), "temperature, °C", "oxygen, mg/L", range(0, 71, 10), range(0, 17, 4))
    xs = np.linspace(0, 35, 141)
    c.segment(f(0, DATA[0][1]), f(DATA[0][1] / FALL, 0), color=WRONG, width=1.4, dash="dashed")
    f.curve((xs, smooth(DATA, xs)), color=ANALYTE, width=2.0)
    for t, y in DATA:
        c.circle(f(t, y), 0.09, n=24, fill=ANALYTE, color="white", width=0.6)
    c.text(f(36, 6.0), STRUT + "smooth curve", pos="below", color=ANALYTE, gap=4)
    c.text(f(38, 8.2), STRUT + "a straight line: nothing left at 67 °C", pos="right", color=WRONG)
    c.circle(f(DATA[0][1] / FALL, 0), 0.09, n=24, fill="white", color=WRONG, width=1.2)
