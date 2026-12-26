"""P7, Chapter 7, fig:btv-lab-seven-resistors. The table of the home lab."""

from _p7 import COPPER, STRUT, ZINC, liquid, meter, page, plate, vessel

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"
SCALE = 0.55                                                                # cm on the page for one cm on the table


@figure("p7-07-lab-seven-resistors", size=(FULL, 3.2), kind="apparatus",
        alt="A wide glass of vinegar. A zinc strip and a copper strip hang in it, 3 centimetres apart and 5 centimetres deep. Above the glass a group of "
            "resistors joins the two strips, and a meter for volts lies across the group.")
def lab(c):
    page(c, FULL, 3.2)
    left, right, floor, level = 4.6, 9.0, 0.4, 0.4 + SCALE * 6
    a, b = 6.8 - SCALE * 1.5, 6.8 + SCALE * 1.5
    top = level + SCALE * 3
    liquid(c, left, floor, right, level)
    plate(c, a - 0.14, level - SCALE * 5, a, top, ZINC)
    plate(c, b, level - SCALE * 5, b + 0.14, top, COPPER)
    vessel(c, left, floor, right, level + 0.9)
    x, y, up, high = (a - 0.07, b + 0.07), top, 6.15, 7.4
    ph.wire(c, [(x[0], y), (x[0], up - 0.35), (4.9, up - 0.35), (4.9, up), (5.7, up)])
    ph.wire(c, [(x[1], y), (x[1], up - 0.35), (8.7, up - 0.35), (8.7, up), (7.9, up)])
    ph.resistor(c, (5.7, up), (7.9, up), iec=True, size=1.0)
    ph.junction(c, (4.9, up))
    ph.junction(c, (8.7, up))
    ph.wire(c, [(4.9, up), (4.9, high), (6.38, high)])
    ph.wire(c, [(8.7, up), (8.7, high), (7.22, high)])
    meter(c, 6.8, high, 0.42)
    c.text((9.0, up), STRUT + "group of resistors", pos="right", gap=0)
    c.text((9.0, high), STRUT + "volts of direct current", pos="right", gap=0)
    c.text((left - 0.2, level + 0.95), STRUT + "zinc", pos="left", gap=0)
    c.segment((left - 0.15, level + 0.95), (a - 0.18, level + 0.95), width=0.6)
    c.text((right + 0.2, level + 0.95), STRUT + "copper", pos="right", gap=0)
    c.segment((right + 0.15, level + 0.95), (b + 0.18, level + 0.95), width=0.6)
    c.text((right + 0.2, 1.4), STRUT + "vinegar", pos="right", gap=0)
    c.arrow((a, 1.6), (b, 1.6), both=True, width=0.8)
    c.text((6.8, 1.65), STRUT + "3 cm", pos="above", gap=1)
