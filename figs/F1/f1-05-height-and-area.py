"""F1, Chapter 5, fig:are-height-and-area. The two peaks of the question of the opening, with their readings and their areas.

The still picture of interactive/peak-widths.
"""

from _f1_05 import A_PEAK, AREA, B_PEAK, THIRD, peak

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph


@figure("f1-05-height-and-area", size=(FULL, 2.7), kind="graph",
        alt="Two peaks against time. Peak A is 100 millivolts high and narrow, with readings every 2 seconds, and its area is 501 "
            "millivolt seconds. Peak B is 50 millivolts high and wider, with readings every 5 seconds, and its area is 627.")
def height_and_area(c):
    f = ph.Frame(c, (0, 70), (0, 115), box=(0, 0, 15.2, 5.8))
    f.axes("", "", "", "", xticks=(0, 10, 20, 30, 40, 50, 60, 70), yticks=(0, 25, 50, 75, 100), over=0.3)
    for (h, s), at, hue, name, size, x in ((A_PEAK, 15, AREA, "A", 501, 18.5), (B_PEAK, 45, THIRD, "B", 627, 52)):
        reads = [(at + s * i, peak(s * i, h, s)) for i in range(-4, 5)]
        assert abs(sum(r for _, r in reads) * s - size) < 0.6
        ts = [at + s * (-4 + 0.1 * i) for i in range(81)]
        c.polygon([f(ts[0], 0), *(f(t, peak(t, h, s, at)) for t in ts), f(ts[-1], 0)], fill=tint(hue, 0.65), color="none", width=0)
        c.curve([f(t, peak(t, h, s, at)) for t in ts], color=hue, width=1.6)
        for t, r in reads:
            c.point(f(t, r), color=hue, r=2.2)
        c.text(f(x, h * 0.86), f"{name}, {size} mV s", pos="right", color=hue, gap=0)
    c.text((0.1, 6.4), "signal (mV)", pos="right", gap=0)
    c.text((15.2, -1.25), "time (s)", pos="left", gap=0)
