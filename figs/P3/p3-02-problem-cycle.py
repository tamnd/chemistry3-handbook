"""P3, Chapter 2, fig:acc-problem-cycle. A round trip of 1 mol of nitrogen: A 10 L, B 20 L at 2.5 bar, C 20 L at 1.25 bar."""

import numpy as np
from _p3 import GREY, HEAT, STRUT, WORK, tint
from _p3_02 import COOL

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

A, B, C = (10, 2.5), (20, 2.5), (20, 1.25)
assert A[0] * A[1] == C[0] * C[1]


@figure("p3-02-problem-cycle", size=(WIDE, 2.55), kind="graph", aspect="auto",
        alt="Pressure against volume. A at 10 litres and 2.5 bar. A straight line to the right to B at 20 litres and 2.5 bar. Straight down to C at 20 litres and 1.25 bar. A curve back up to A. Arrows show this direction.")
def cycle(c):
    ph.plot_frame(c, 0, 24, 0, 3.2, x="V", xunit="L", y="p", yunit="bar", xticks=(0, 10, 20), yticks=(0, 1.25, 2.5), yticklabels=("0", "1.25", "2.5"))
    curve = [(v, 25 / v) for v in np.linspace(20, 10, 60)]
    c.polygon([A, B, *curve], fill=tint(GREY, 0.85), color=None)
    c.segment(A, B, color=HEAT, width=2.2)
    c.segment(B, C, color=WORK, width=2.2)
    c.path(curve, color=COOL, width=2.2)
    c.arrow((14.4, 2.5), (15.4, 2.5), color=HEAT, width=2.2)
    c.arrow((20, 1.95), (20, 1.8), color=WORK, width=2.2)
    c.arrow(curve[30], curve[33], color=COOL, width=2.2)
    for q, name, side in ((A, "A", "above left"), (B, "B", "above right"), (C, "C", "below right")):
        c.point(q, color="ink", r=3.4)
        c.text(q, name, pos=side, gap=3)
