"""P7, Chapter 1, fig:mob-lab-box-with-strips. The box of the home lab, seen from above."""

from _p7 import COPPER, STRUT, WATER, ZINC, meter, page, tint

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"
LENGTH, WIDTH, STRIP = 13.0, 6.0, 1.0        # cm, inside
MARKS = (3.5, 5.0, 8.0, 9.5)
assert MARKS[3] - MARKS[0] == 6 and MARKS[2] - MARKS[1] == 3 and MARKS[0] == LENGTH - MARKS[3]


@figure("p7-01-lab-box-with-strips", size=(FULL, 3.5), kind="apparatus",
        alt="A box from above, 13 centimetres long and 6 wide, with liquid. A zinc strip lies on the left short wall and a copper "
            "strip on the right short wall, joined below through a resistor of 100 ohm. Two copper strips lie flat on the upper "
            "long wall at 3.5 and 9.5 centimetres and are joined to a meter for volts. Two more marks are at 5 and 8 centimetres.")
def lab_box(c):
    page(c, FULL, 3.5)
    k, x0, y0 = 0.68, 2.3, 2.2
    x1, y1 = x0 + k * LENGTH, y0 + k * WIDTH
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, width=1.6, fill=tint(WATER, 0.86), layer=BACK)
    m = (y0 + y1) / 2
    half, thick = k * STRIP / 2, 0.16

    def strip(xa, ya, xb, yb, colour):
        c.path([(xa, ya), (xb, ya), (xb, yb), (xa, yb)], closed=True, width=0.7, fill=tint(colour, 0.1))

    strip(x0, m - half, x0 + thick, m + half, ZINC)
    strip(x1 - thick, m - half, x1, m + half, COPPER)
    ph.wire(c, [(x0, m), (x0 - 0.75, m), (x0 - 0.75, 1.1), (6.0, 1.1)])
    ph.wire(c, [(x1, m), (x1 + 0.75, m), (x1 + 0.75, 1.1), (7.4, 1.1)])
    ph.resistor(c, (6.0, 1.1), (7.4, 1.1), iec=True, size=0.95)
    c.text((6.7, 0.88), STRUT + "100 ohm", pos="below", gap=0)
    c.text((x0 + 0.3, m), STRUT + "zinc", pos="right", gap=0)
    c.text((x1 - 0.3, m), STRUT + "copper", pos="left", gap=0)
    probes = [x0 + k * t for t in (MARKS[0], MARKS[3])]
    for x in probes:
        strip(x - half, y1 - thick, x + half, y1, COPPER)
        c.text((x, y1 - 0.2), STRUT + "copper", pos="below", gap=0)
    for t in MARKS[1:3]:
        c.segment((x0 + k * t, y1 - 0.18), (x0 + k * t, y1 + 0.18), width=1.0)
    ym = 7.75
    ph.wire(c, [(probes[0], y1), (probes[0], ym), ((probes[0] + probes[1]) / 2 - 0.45, ym)])
    ph.wire(c, [(probes[1], y1), (probes[1], ym), ((probes[0] + probes[1]) / 2 + 0.45, ym)])
    meter(c, (probes[0] + probes[1]) / 2, ym, 0.45)
    for t in MARKS:
        dx = -0.3 if t == MARKS[0] else 0.3 if t == MARKS[3] else 0
        c.text((x0 + k * t + dx, y1 + 0.2), STRUT + f"{t:g}", pos="above" if not dx else ("above left" if dx < 0 else "above right"), gap=0)
    c.text((0.1, y1 + 0.45), STRUT + "marks in cm", pos="right", gap=0)
    ph.dimension(c, (x0, y0), (x1, y0), None, offset=-0.4)
    c.text(((x0 + x1) / 2, y0 + 0.02), STRUT + "13 cm", pos="above", gap=1)
    ph.dimension(c, (x0 + 1.75, y0), (x0 + 1.75, y1), None, offset=0.0, ext=False)
    c.text((x0 + 1.85, y0 + 0.75), STRUT + "6 cm", pos="right", gap=0)
