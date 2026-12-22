"""F1, Chapter 4, fig:slo-height-or-slope. Two concentrations that cross: the same height, and two slopes."""

import math

from _f1_04 import AIR, SLOPE

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

A0, KA = 10.0, 0.25                                    # mmol/L and 1/min, substance A
AT = 5.0                                               # min, where they cross
KB = 0.08                                              # 1/min, substance B
B0 = A0 * math.exp((KB - KA) * AT)                     # mmol/L, so that B has the height of A at 5 min
HEIGHT = A0 * math.exp(-KA * AT)
assert math.isclose(B0 * math.exp(-KB * AT), HEIGHT)
assert (round(HEIGHT, 1), round(B0, 1), round(-KA * HEIGHT, 2), round(-KB * HEIGHT, 2)) == (2.9, 4.3, -0.72, -0.23)


@figure("f1-04-height-or-slope", size=(WIDE, 2.6), aspect="auto", kind="graph",
        alt="Two falling curves of a concentration against the time. A starts at 10 millimoles per litre and falls fast, B "
            "starts at 4.3 and falls slowly. They cross at 5 minutes at the height 2.9. The line that touches A there has "
            "the slope minus 0.72, and the line that touches B has the slope minus 0.23.")
def height_or_slope(c):
    ph.plot_frame(c, 0, 12, 0, 10.5, x="t", y="c", xunit="min", yunit="mmol/L", xticks=range(0, 13, 2), yticks=(0, 2, 4, 6, 8, 10))
    ts = [0.1 * i for i in range(118)]
    c.curve([(t, A0 * math.exp(-KA * t)) for t in ts], color=SLOPE, width=1.4)
    c.curve([(t, B0 * math.exp(-KB * t)) for t in ts], color=AIR, width=1.4)
    for k, colour, half in ((KA, SLOPE, 2.6), (KB, AIR, 3.6)):
        c.segment((AT - half, HEIGHT * (1 + k * half)), (AT + half, HEIGHT * (1 - k * half)), color=colour, width=0.8, dash="dashed")
    c.points([(AT, HEIGHT)], color="ink", r=2.6)
    c.label((1.3, A0 * math.exp(-KA * 1.3)), r"\mathrm{A}", pos="above right", color=SLOPE)
    c.label((11.2, B0 * math.exp(-KB * 11.2)), r"\mathrm{B}", pos="above", color=AIR)
    c.text((AT, HEIGHT), "same height, two slopes", pos="above right", gap=6)
