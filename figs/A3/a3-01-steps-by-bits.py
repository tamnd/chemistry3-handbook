"""A3, Chapter 1, fig:ins-steps-by-bits. One slow wave with 3, 6 and 10 bits on a range of 2 V. The page has interactive/steps-by-bits."""

import math

from _a3 import ANALYTE, model, page
from _a3_01 import plot
from chb.figlib import FULL, figure


def wave(t):
    """The signal in volts, t from 0 to 1, on a range from 0 to 2 V."""
    return 1.0 + 0.55 * math.sin(2 * math.pi * t) + 0.2 * math.sin(6 * math.pi * t + 0.6)


def rounded(u, bits, top=2.0):
    """The nearest of the 2^bits levels k * step, with step = top / 2^bits."""
    step = top / 2 ** bits
    return step * min(2 ** bits - 1, math.floor(u / step + 0.5))


@figure("a3-01-steps-by-bits", size=(FULL, 2.3), kind="graph",
        alt="Three graphs of the same wave between 0 and 2 volts. With 3 bits the converter gives a rough staircase with steps of 0.25 volts. With 6 bits "
            "the steps of 0.031 volts are small teeth. With 10 bits the staircase cannot be told from the wave.")
def bits(c):
    page(c, FULL, 2.3)
    for k, n in enumerate((3, 6, 10)):
        a = 0.95 + 4.3 * k
        f = plot(c, (a, 0.85, a + 3.75, 4.5), (0, 1), (0, 2), (), (0, 1, 2) if k == 0 else (0, 1, 2), "time", "voltage, V" if k == 0 else "",
                 yl=None if k == 0 else ("", "", ""), drop=0.4)
        c.text((a + 1.9, 5.45), rf"\strut {n} bits")
        f.curve(wave, 0, 1, color="muted", width=2.4)
        pts, last = [], None
        for i in range(1201):
            t = i / 1200
            y = rounded(wave(t), n)
            if last is not None and y != last:
                pts.append(tuple(f(t, last)))
            if y != last or i == 1200:
                pts.append(tuple(f(t, y)))
            last = y
        c.path(pts, color=ANALYTE, width=0.9)
    model(c, 13.3, 5.45)
