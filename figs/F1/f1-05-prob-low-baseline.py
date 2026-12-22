"""F1, Chapter 5, fig:are-prob-low-baseline. The same wrong strip under a large and under a small peak."""

import math

from _f1_05 import AREA, CURVE, GAP, peak

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph

S = 3.0                                                # s, so the foot is about 20 s wide
BIG, SMALL = (a / (S * math.sqrt(2 * math.pi)) for a in (400, 40))      # mV, the heights


@figure("f1-05-prob-low-baseline", size=(FULL, 2.6), kind="graph",
        alt="Two peaks on the same scale in millivolts against the time in seconds. The large one is 53 millivolts high and the small one "
            "5.3. Under each of them lies a brown strip, 20 seconds wide and 2 millivolts high. Under the small peak it is as large "
            "as the peak itself.")
def prob_low_baseline(c):
    assert round(BIG) == 53 and round(SMALL, 1) == 5.3
    f = ph.Frame(c, (0, 60), (-2, 60), box=(0, 0, 14.8, 5.4))
    for h, at in ((BIG, 15), (SMALL, 45)):
        ts = [at - 10 + 0.25 * i for i in range(81)]
        c.polygon([f(at - 10, -2), f(at + 10, -2), f(at + 10, 0), f(at - 10, 0)], fill=tint(GAP, 0.35), color="none", width=0)
        c.polygon([f(at - 10, 0), *(f(t, peak(t, h, S, at)) for t in ts), f(at + 10, 0)], fill=tint(AREA, 0.6), color="none", width=0)
    f.axes("", "", "", "", xticks=(0, 10, 20, 30, 40, 50, 60), yticks=(0, 20, 40, 60), over=0.3)
    ts = [0.25 * i for i in range(241)]
    c.curve([f(t, peak(t, BIG, S, 15) + peak(t, SMALL, S, 45)) for t in ts], color=CURVE, width=1.6)
    c.text(f(19, 44), "400 mV s", pos="right", color=AREA, gap=0)
    c.text(f(45, 11), "40 mV s", pos="center", color=AREA)
    c.text((0.1, 6.1), "signal (mV)", pos="right", gap=0)
    c.text((14.8, -1.25), "time (s)", pos="left", gap=0)
