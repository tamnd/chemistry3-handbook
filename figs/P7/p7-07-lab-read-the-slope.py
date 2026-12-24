"""P7, Chapter 7, fig:btv-lab-read-the-slope. The slopes of the simulated readings of the lab, and the line through them."""

import math

from _p7 import STRUT, invented, page
from _p7_07 import GROUPS, line, names, steps

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

MEAN = (628.0, 594.0, 562.0, 499.0, 420.0, 365.5, 298.0)                       # mV, simulated in the text; the group of 333 is kept as a test
USED = [(u / r, u) for u, r in zip(MEAN, GROUPS, strict=True) if round(r) != 333]
POINTS = steps(USED)
K, B = line(POINTS)
assert [round(s) for _, s in POINTS] == [172, 210, 253, 349, 490] and round(B) == 131 and round(K) == 313
assert round(K / math.log(10)) == 136


@figure("p7-07-lab-read-the-slope", size=(FULL, 2.8), kind="graph",
        alt="The slope of each step in millivolts for a factor of ten, from 0 to 600, against the mean current from 0 to 1.4 milliamperes. Five open rings rise "
            "from 172 to 490 and lie close to a straight line that starts at 131. A dashed line, the inputs of the program, starts at 120 and "
            "is a little steeper.")
def read(c):
    page(c, FULL, 2.8)
    f = ph.Frame(c, (0, 1.4), (0, 640), box=(1.5, 1.3, 10.4, 6.0))
    f.axes("", "", "", "", xticks=[0.2 * k for k in range(8)], yticks=(0, 200, 400, 600), over=0.15)
    names(c, f, "mean current of the step, mA", "slope of the step, mV for a factor of ten", down=0.85, up=0.2)
    c.segment(f(0, B), f(1.3, B + 1.3 * K), color="accent", width=1.5)
    c.segment(f(0, 120), f(1.3, 120 + 1.3 * 0.15 * math.log(10) * 1000), dash="dashed", width=0.9)
    invented(c, [f(i, s) for i, s in POINTS])
    c.text(f(0.02, 70), STRUT + "131 mV", pos="right", color="accent", gap=0)
    c.text(f(1.3, B + 1.3 * K), STRUT + "136 ohm", pos="right", color="accent", gap=0)
    c.text(f(0.87, 285), STRUT + "dashed: 120 mV", pos="right", gap=0)
    c.text(f(0.87, 225), STRUT + "and 150 ohm", pos="right", gap=0)
    c.text(f(0.05, 560), STRUT + "open rings: simulated", pos="right", gap=0)
