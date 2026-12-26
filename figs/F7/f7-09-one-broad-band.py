"""F7, Chapter 9, fig:see-one-broad. Two equal bands 6 per centimetre apart, drawn with three widths."""

import math

from _f7 import page
from _f7_09 import INFRARED

from chb.figlib import FULL, figure

GAP = 6.0


def hill(x, at, width):
    return math.exp(-4 * math.log(2) * ((x - at) / width) ** 2)


def both(x, width):
    return hill(x, -GAP / 2, width) + hill(x, GAP / 2, width)


@figure("f7-09-one-broad-band", size=(FULL, 2.4), kind="graph",
        alt="Three graphs of two equal hills whose tops are 6 per centimetre apart. With a width of 3 there are two hills with a deep valley. With a width of 6 there is a flat valley. With a width of 9 there is only one broad hill.")
def three(c):
    page(c, FULL, 2.4)
    tops = []
    for k, width in enumerate((3, 6, 9)):
        x0, y0 = 2.25 + 4.48 * k, 1.35
        xs = [-14 + 28 * j / 168 for j in range(169)]
        sx, sy = 0.145, 2.35 / max(1.0, both(0, 9), both(3, 3))
        for s in (-1, 1):
            c.path([(x0 + sx * x, y0 + sy * hill(x, s * GAP / 2, width)) for x in xs], color="muted", width=0.9, dash="dashed")
        c.path([(x0 + sx * x, y0 + sy * both(x, width)) for x in xs], color=INFRARED, width=2.2)
        c.segment((x0 - 2.05, y0), (x0 + 2.05, y0), width=1.0)
        for s in (-1, 1):
            c.segment((x0 + sx * s * 3, y0), (x0 + sx * s * 3, y0 - 0.14), width=1.0)
        c.text((x0, 5.6), f"width {width}")
        c.text((x0, 0.8), "6 apart", size="small", color="mutedtext")
        ys = [both(x, width) for x in xs]
        tops.append(sum(1 for j in range(1, 168) if ys[j] > ys[j - 1] and ys[j] >= ys[j + 1]))
    assert tops == [2, 2, 1]
    c.label((6.73, 0.25), r"\text{widths and distance in } \mathrm{cm^{-1}}", pos="center", size="small", color="mutedtext")
