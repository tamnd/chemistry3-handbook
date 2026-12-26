"""P7, Chapter 11, fig:imp-small-enough. Three waves on a bent curve."""

import math

from _p7 import OXIDIZED, page
from _p7_11 import STRUT, VOLTAGE, F, R, T, say
from _p7_05 import graph

from chb.figlib import FULL, figure

K = F / (R * T) / 1000 / 2                                    # 1/mV, one half of f


def j(mv):
    """The current in units of the exchange current, for a symmetry factor of one half."""
    return 2 * math.sinh(K * mv)


def first(height):
    """The height of the wave of the same frequency in the answer, over the height on a straight line."""
    n = 720
    s = sum(j(height * math.cos(2 * math.pi * k / n)) * math.cos(2 * math.pi * k / n) for k in range(n)) * 2 / n
    return s / (2 * K * height)


CASES = (10, 50, 100)
assert [round(100 * (first(h) - 1), 1) for h in CASES] == [0.5, 12.3, 55.4]


@figure("p7-11-small-enough", size=(FULL, 2.9), kind="graph",
        alt="Left: the bent curve of current against push from -110 to 110 millivolts, with its tangent. Three double arrows mark swings of 10, 50 and 100 millivolts. Right: the three answers in time, "
            "each beside the wave that a straight line would give. For 10 millivolts the two agree, for 50 the answer is a little taller, and for 100 it is much taller, with sharp tops.")
def small(c):
    page(c, FULL, 2.9)
    f = graph(c, (-115, 115), (-9, 9), (1.3, 1.1, 6.6, 6.5), (-100, -50, 0, 50, 100), (-8, -4, 0, 4, 8), "push away from rest, mV", r"current, in units of $j_0$",
              xl=["−100", "−50", "0", "50", "100"], yl=["−8", "−4", "0", "4", "8"])
    c.segment(f(-115, -230 * K), f(115, 230 * K), color="muted", width=0.8, dash="dashed")
    c.curve([f(v, j(v)) for v in range(-115, 116, 3)])
    for h, y in zip(CASES, (-3.4, -5.2, -7.0), strict=True):
        x0, x1 = f(-h, 0)[0], f(h, 0)[0]
        c.path([(x0, f(0, y)[1]), (x1, f(0, y)[1])], color=OXIDIZED, width=1.4, arrow="<->")
        for v in (-h, h):
            c.segment(f(v, y), f(v, j(v)), color=OXIDIZED, width=0.5, dash="dotted")
    for k, h in enumerate(CASES):
        x0, x1, y = 8.0, 11.0, 6.1 - 2.25 * k
        c.segment((x0, y), (x1, y), color="light", width=0.6)
        for bent in (False, True):
            pts = []
            for i in range(161):
                v = h * math.cos(2 * math.pi * 1.5 * i / 160)
                pts.append((x0 + (x1 - x0) * i / 160, y + 0.55 * (j(v) if bent else 2 * K * v) / (2 * K * h)))
            c.curve(pts, color=VOLTAGE if bent else "ink", dash="solid" if bent else "dashed", width=1.5 if bent else 0.8)
        say(c, (11.15, y + 0.25), f"{h} mV:", gap=1)
        say(c, (11.15, y - 0.25), (r"0.5\,\%", r"12\,\%", r"55\,\%")[k] + " more", gap=1)
