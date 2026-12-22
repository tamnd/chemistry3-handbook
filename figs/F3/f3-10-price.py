"""F3, Chapter 10, fig:odd-price. The scatter of three answers, if one reading scatters by 1."""

import math

from _f3_10 import FAR, READ, near, tint

from chb.figlib import WIDE, figure

# Lieblein 1952, Table 1b, for the closest pair of three (0.7986); the other three are 1/sqrt(n).
BARS = (("one reading", 1.0, "muted"), ("the closest two of three", 0.7986, FAR), ("two taken blindly", 1 / math.sqrt(2), READ),
        ("all three", 1 / math.sqrt(3), READ))


@figure("f3-10-price", size=(WIDE, 1.9), kind="graph",
        alt="Four bars for the scatter of the answer: one reading 1.00, the closest two of three 0.80, two taken blindly 0.71, all three 0.58.")
def price(c):
    assert near(BARS[1][1], 0.80, 2) and near(BARS[2][1], 0.71, 2) and near(BARS[3][1], 0.58, 2)
    for k, (words, v, colour) in enumerate(BARS):
        y = -0.85 * k
        fill = tint("ink", 0.75) if colour == "muted" else colour
        c.polygon([(0, y), (6.0 * v, y), (6.0 * v, y + 0.5), (0, y + 0.5)], fill=fill, color=fill, width=0.3)
        c.text((-0.2, y + 0.25), words, pos="left", gap=0)
        c.text((6.0 * v + 0.15, y + 0.25), f"{v:.2f}", pos="right", gap=0)
    c.segment((0, -2.75), (0, 0.7), width=0.6)
