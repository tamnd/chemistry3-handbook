"""F1, Chapter 5, fig:are-prob-tail. A peak with a tail, read every 2 seconds."""

import math

from _f1_05 import AREA, CURVE, peak

from chb.figlib import WIDE, figure, tint
from chb.figlib import physics as ph

READ = (0, 0.9, 10.8, 48.5, 80.0, 53.6, 35.9, 24.1, 16.2, 10.8, 7.3, 4.9, 3.3, 2.2, 1.5)


def signal(t):
    return peak(t, 80, 2, 8) if t < 8 else 80 * math.exp(-(t - 8) / 5)


@figure("f1-05-prob-tail", size=(WIDE, 2.8), kind="graph",
        alt="A signal in millivolts against the time from 0 to 28 seconds, with 15 readings joined by straight lines. It rises steeply to 80 at 8 "
            "seconds and falls slowly in a long tail to 1.5 at 28 seconds.")
def prob_tail(c):
    assert all(abs(signal(2 * i) - y) < 0.06 for i, y in enumerate(READ)) and abs(2 * (sum(READ) - 0.75) - 598.5) < 1e-9
    f = ph.Frame(c, (0, 29), (0, 90), box=(0, 0, 11.6, 6.2))
    spots = [f(2 * i, y) for i, y in enumerate(READ)]
    c.polygon([f(0, 0), *spots, f(28, 0)], fill=tint(AREA, 0.7), color="none", width=0)
    f.axes("", "", "", "", xticks=(0, 4, 8, 12, 16, 20, 24, 28), yticks=(0, 20, 40, 60, 80), over=0.3)
    c.path(spots, color=CURVE, width=1.3)
    c.points(spots, color=CURVE, r=2.4)
    c.text((0.1, 6.9), "signal (mV)", pos="right", gap=0)
    c.text((11.6, -1.25), "time (s)", pos="left", gap=0)
