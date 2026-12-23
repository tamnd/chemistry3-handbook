"""P4, Chapter 2, fig:fad-check-order-zero. Three runs that begin on one line: a cut thread, a full surface, order one."""

import math

from _p4_02 import WIDE, busy_curve, frame, page

from chb.figlib import figure

B = busy_curve(1, 0.08, 0.108, 20)


@figure("p4-02-check-order-zero", size=(WIDE, 2.4), kind="graph",
        alt="Three runs that begin at 1 with the same slope. Run A is a straight line that breaks off at zero after 10 minutes. Run B lies on it "
            "for the greater part, bends near its end and creeps to zero. Run C leaves the line early, and after 20 minutes it still has 0.14.")
def zero(c):
    page(c, WIDE, 2.4)
    f = frame(c, (0, 20), (0, 1), (1.2, 0.9, 9.9, 5.4))
    f.axes("t", "c/c_0", "min", xticks=range(0, 21, 5), yticks=(0, 0.25, 0.5, 0.75, 1), yticklabels=["0", "0.25", "0.5", "0.75", "1"], over=0.25)
    c.path([f(0, 1), f(10, 0)], color="ink", width=1.5)
    c.path([f(*p) for p in B], color="ink", width=1.3, dash="dashed")
    f.curve(lambda t: math.exp(-t / 10), 0, 20, color="ink", width=1.3, dash="dash dot")
    c.label(f(8.2, 0.18), "A", pos="below left", gap=3)
    c.label(f(11.2, 0.055), "B", pos="above right", gap=2)
    c.label(f(14, math.exp(-1.4)), "C", pos="above right", gap=3)
