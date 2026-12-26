"""A3, Chapter 1, fig:ins-few-steps. A band of 0.1 V on a converter with 1024 steps from 0 to 5 V, without and with an amplifier."""

import math

from _a3 import ANALYTE, DISTURB, STRUT, model, page
from _a3_01 import plot
from chb.figlib import FULL, figure


def band(t):
    """The signal in volts, between 0 and 0.1."""
    return 0.05 + 0.049 * math.sin(2 * math.pi * t) * (0.75 + 0.25 * math.cos(4 * math.pi * t))


def staircase(f, signal, step):
    pts, last = [], None
    for i in range(1001):
        t = i / 1000
        y = step * round(signal(t) / step)
        if last is not None and y != last:
            pts.append(tuple(f(t, last)))
        if y != last or i == 1000:
            pts.append(tuple(f(t, y)))
        last = y
    f.c.path(pts, color=ANALYTE, width=1.3)


@figure("a3-01-small-signal-few-steps", size=(FULL, 2.6), kind="graph",
        alt="Three graphs. Left: on a range from 0 to 5 volts the band is a thin line at the bottom. Middle: the same band drawn larger, from 0 to 0.1 volts, is a "
            "staircase of about 20 steps. Right: behind an amplifier with the factor 50 the wave fills the range from 0 to 5 volts and looks smooth.")
def few(c):
    page(c, FULL, 2.6)
    f = plot(c, (0.8, 1.35, 3.6, 5.0), (0, 1), (0, 5), (), (0, 1, 2, 3, 4, 5), "", "voltage, V")
    f.curve(band, 0, 1, color=ANALYTE, width=1.6)
    a, b = f(1, 0), f(1, 0.1)
    g = plot(c, (4.9, 1.35, 7.9, 5.0), (0, 1), (0, 0.1), (), (0, 0.05, 0.1), "", "")
    c.segment((a[0], b[1]), (4.1, 5.0), color=DISTURB, width=0.7, dash="dashed")
    staircase(g, band, 5 / 1024)
    h = plot(c, (9.9, 1.35, 13.1, 5.0), (0, 1), (0, 5), (), (0, 1, 2, 3, 4, 5), "", "")
    staircase(h, lambda t: 50 * band(t), 5 / 1024)
    c.arrow((8.1, 3.2), (9.4, 3.2), color="ink", width=1.4)
    c.text((8.75, 3.6), r"$\times 50$")
    c.text((2.2, 0.85), STRUT + "the whole range")
    c.text((6.4, 0.85), STRUT + "the band, larger")
    c.text((6.4, 0.35), STRUT + "20 steps", color=ANALYTE)
    c.text((11.5, 0.85), STRUT + "an amplifier first")
    c.text((11.5, 0.35), STRUT + "1024 steps", color=ANALYTE)
    model(c, 13.3, 6.2)
