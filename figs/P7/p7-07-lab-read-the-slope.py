"""P7, Chapter 7, fig:btv-lab-read-the-slope. The slopes of the simulated readings of the lab, and the line through them."""

import math

from _p7 import STRUT, invented, page
from _p7_07 import GROUPS, line, names, steps

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

MEAN = (507.0, 469.0, 433.0, 362.0, 279.5, 228.5, 173.0)                       # mV, simulated in the text; the group of 33 is kept as a test
USED = [(u / r, u) for u, r in zip(MEAN, GROUPS, strict=True) if round(r) != 33]
POINTS = steps(USED)
K, B = line(POINTS)
assert [round(s) for _, s in POINTS] == [202, 255, 318, 437, 562] and round(B) == 137 and round(K, 1) == 61.3
assert round(K / math.log(10)) == 27


@figure("p7-07-lab-read-the-slope", size=(FULL, 2.8), kind="graph",
        alt="The slope of each step in millivolts for a factor of ten, from 0 to 600, against the mean current from 0 to 8 milliamperes. Five open rings rise "
            "from 202 to 562 and lie close to a straight line that starts at 137. A dashed line, the inputs of the program, starts at 120 and "
            "is a little steeper.")
def read(c):
    page(c, FULL, 2.8)
    f = ph.Frame(c, (0, 8), (0, 640), box=(1.5, 1.3, 10.4, 6.0))
    f.axes("", "", "", "", xticks=range(9), yticks=(0, 200, 400, 600), over=0.15)
    names(c, f, "mean current of the step, mA", "slope of the step, mV for a factor of ten", down=0.85, up=0.2)
    c.segment(f(0, B), f(7.6, B + 7.6 * K), color="accent", width=1.5)
    c.segment(f(0, 120), f(7.4, 120 + 7.4 * 30 * math.log(10)), dash="dashed", width=0.9)
    invented(c, [f(i, s) for i, s in POINTS])
    c.text(f(0.12, 70), STRUT + "137 mV", pos="right", color="accent", gap=0)
    c.text(f(7.6, B + 7.6 * K) + (0.2, -0.1), STRUT + "27 ohm", pos="right", color="accent", gap=0)
    c.text(f(5.0, 345), STRUT + "dashed: 120 mV", pos="right", gap=0)
    c.text(f(5.0, 285), STRUT + "and 30 ohm", pos="right", gap=0)
    c.text(f(0.3, 560), STRUT + "open rings: simulated", pos="right", gap=0)
