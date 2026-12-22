"""F1, Chapter 12, fig:apx-prob-one-percent. Molybdenum-99 for three days with its tangent."""

import math

from _f1_12 import EXACT, SHORT
from _f1_12d import MO

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


@figure("f1-12-prob-one-percent", size=(WIDE, 2.7), kind="graph",
        alt="The share of molybdenum-99 that is left, for 72 hours. The curve falls from 1 to 0.47. The straight line starts with it, cannot be told from it "
            "in the first 10 hours, and is at 0.24 after 72 hours.")
def prob_one_percent(c):
    f = ph.Frame(c, (0, 75), (0, 1.08), box=(0, 0, 13.4, 8.8))
    f.axes("", "", "", "", xticks=(0, 12, 24, 36, 48, 60, 72), yticks=(0, 0.2, 0.4, 0.6, 0.8, 1), over=0.25, grid=True)
    c.text((13.9, 0), "h", pos="right", gap=0)
    c.text((0.3, 9.4), "share left", pos="right", gap=0)
    k = MO / 24
    c.segment(f(0, 1), f(72, 1 - 72 * k), color=SHORT, width=1.4)
    c.curve(f.fn(lambda t: math.exp(-k * t), 0, 72), color=EXACT, width=1.9)
    assert (round(math.exp(-72 * k), 2), round(1 - 72 * k, 2)) == (0.47, 0.24)
    c.text(f(54, 0.62), "curve", pos="right", gap=0, color=EXACT)
    c.text(f(44, 0.42), "tangent", pos="left", gap=0, color=SHORT)
