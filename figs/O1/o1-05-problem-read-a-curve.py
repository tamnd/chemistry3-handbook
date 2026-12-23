"""O1, Chapter 5, fig:trn-problem-curve. An invented curve with three valleys of different depth."""

import math

from _o1_05 import COLD, page, shares, turn_axes

from chb.figlib import WIDE, figure

H = 2.3
STOPS = ((0, 20), (60, 2), (120, 12), (180, 0), (240, 15), (300, 5), (360, 20))
assert [round(100 * float(v), 1) for v in shares((0, 2, 5))] == [63.3, 28.3, 8.4]


def energy(a):
    for (x0, y0), (x1, y1) in zip(STOPS, STOPS[1:], strict=False):
        if x0 <= a <= x1:
            return y0 + (y1 - y0) * (1 - math.cos(math.pi * (a - x0) / (x1 - x0))) / 2
    raise ValueError(a)


@figure("o1-05-problem-read-a-curve", size=(WIDE, H), aspect="auto", kind="graph",
        alt="A curve of energy against turn angle. Hills: 20 kilojoules per mole at 0 degrees, 12 at 120 and 15 at 240. Valleys: 2 at 60 degrees, 0 at 180 and 5 at 300.")
def read_a_curve(c):
    page(c, WIDE, H)
    f = turn_axes(c, (1.6, 1.35, 10.0, 5.0), 20, (0, 5, 10, 15, 20))
    x = [2 * k for k in range(181)]
    f.curve((x, [energy(a) for a in x]), color=COLD)
