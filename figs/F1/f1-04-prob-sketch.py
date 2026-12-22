"""F1, Chapter 4, fig:slo-prob-sketch. A made-up concentration of three straight pieces."""

from _f1_04 import AIR

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

POINTS = ((0, 0.0), (1, 0.6), (5, 0.0), (6, 0.0))      # h, mmol/L
assert [round((b[1] - a[1]) / (b[0] - a[0]), 3) for a, b in zip(POINTS, POINTS[1:], strict=False)] == [0.6, -0.15, 0.0]


@figure("f1-04-prob-sketch", size=(WIDE, 2.0), aspect="auto", kind="graph",
        alt="A concentration over six hours, of three straight pieces. It rises from 0 to 0.6 millimoles per litre in the first "
            "hour, falls to 0 at five hours, and stays at 0.")
def prob_sketch(c):
    ph.plot_frame(c, 0, 6.2, 0, 0.7, x="t", y="c", xunit="h", yunit="mmol/L", xticks=range(0, 7), yticks=(0, 0.2, 0.4, 0.6))
    c.path(POINTS, color=AIR, width=1.8)
