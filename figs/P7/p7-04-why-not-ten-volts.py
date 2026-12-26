"""P7, Chapter 4, fig:lay-why-not-ten-volts. The limit of one cell, and cells in a row for 5.5 V."""

import math

from _p7 import STRUT, WATER, page, tint

from chb.figlib import FULL, figure

WATER_LIMIT, ORGANIC = 1.23, 2.7
FEW, MANY = math.ceil(5.5 / ORGANIC - 0.05), math.ceil(5.5 / WATER_LIMIT)
assert (FEW, MANY) == (2, 5)


@figure("p7-04-why-not-ten-volts", size=(FULL, 2.5), kind="graph",
        alt="A ruler from 0 to 6 volts with three rows of bars. One cell with water: 1.23 volts. One cell with an organic liquid: 2.5 to 2.7 volts. The disc says 5.5 "
            "volts: two long bars of 2.75 or five short bars of 1.1 end to end.")
def limits(c):
    page(c, FULL, 2.5)

    def at(v):
        return 4.6 + 1.35 * v
    c.segment((at(0), 0.95), (at(6.1), 0.95), width=0.9, arrow="->")
    for v in range(7):
        c.segment((at(v), 0.95), (at(v), 5.55), width=0.4, color="muted", dash="dotted")
        c.text((at(v), 0.62), STRUT + str(v))
    c.text((at(6.1), 0.25), STRUT + "volts", pos="left", gap=0)

    def bar(a, b, y, ink, light):
        c.path([(at(a), y - 0.27), (at(b), y - 0.27), (at(b), y + 0.27), (at(a), y + 0.27)], closed=True, width=0.8, fill=tint(ink, light))
    bar(0, 1.23, 5.0, WATER, 0.5)
    c.text((4.4, 5.0), STRUT + "one cell, water", pos="left", gap=0)
    c.text((at(1.23), 5.0), STRUT + "1.23 V, then gas", pos="right", gap=3)
    bar(0, 2.5, 3.95, "#8A9099", 0.35)
    bar(2.5, 2.7, 3.95, "#8A9099", 0.75)
    c.text((4.4, 3.95), STRUT + "one cell, organic liquid", pos="left", gap=0)
    c.text((at(2.7), 3.95), STRUT + "2.5 to 2.7 V", pos="right", gap=3)
    for k in range(2):
        bar(2.75 * k, 2.75 * (k + 1), 2.7, "#8A9099", 0.35)
    for k in range(5):
        bar(1.1 * k, 1.1 * (k + 1), 1.85, WATER, 0.5)
    c.text((4.4, 2.7), STRUT + "5.5 V on the disc: two", pos="left", gap=0)
    c.text((4.4, 1.85), STRUT + "or five in a row", pos="left", gap=0)
