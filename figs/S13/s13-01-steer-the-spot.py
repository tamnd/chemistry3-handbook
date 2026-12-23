"""S13, Chapter 1, fig:ray-steer. The place of the green spot for three voltages: 8 mm on 110 mm of path at 225 V, and in
proportion to the voltage. The still picture of interactive/steer-the-spot."""

import csv
import os

from _s13_01 import ELECTRON, GLOW, WIDE, bend, figure, page, plate

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../data/S13/thomson-1897/extract/plates.csv"), encoding="utf-8") as f:
    ROW = next(csv.DictReader(f))
FIELD = float(ROW["plates"]) * 1e-8                    # V/cm: the unit of the paper is 1e-8 V
VOLT = FIELD * 1.5                                     # the plates are 1.5 cm apart
SHIFT = float(ROW["shift"]) / VOLT                     # mm for each volt, on 110 mm of path
assert round(VOLT) == 225 and round(75 * SHIFT, 1) == 2.7 and round(150 * SHIFT, 1) == 5.3


@figure("s13-01-steer-the-spot", size=(WIDE, 2.0), kind="graph",
        alt="A ray comes from the left between two plates, the upper one plus. After the plates three blue lines go to a scale in "
            "millimetres at the right. The spot is at 0 mm for 0 volts, at 2.7 mm for 75 volts, at 5.3 mm for 150 volts and at "
            "8.0 mm for 225 volts.")
def steer(c):
    page(c, WIDE, 2.0)
    y, x0, x1, xs, mm = 1.4, 1.4, 3.6, 8.2, 0.36       # 0.36 cm on the page is one millimetre of the scale
    plate(c, x0, x1, y + 0.95, 0.2, 1)
    plate(c, x0, x1, y - 0.75, 0.2, -1)
    c.segment((0.3, y), (x0, y), color=ELECTRON, width=1.5)
    c.segment((xs, y - 0.5), (xs, y + 9 * mm), color="ink", width=1.0)
    for k in range(-1, 10):
        c.segment((xs, y + k * mm), (xs + (0.16 if k % 2 == 0 else 0.09), y + k * mm), color="ink", width=0.7)
        if k % 2 == 0:
            c.text((xs + 0.18, y + k * mm), f"{k}", pos="right", gap=2)
    c.text((xs + 0.75, y + 9 * mm), "mm", pos="center")
    for v in (0, 75, 150, 225):
        up = v * SHIFT * mm
        pts = bend(x0, x1, y, up / (xs - (x0 + x1) / 2), xs)
        c.path(pts, color=ELECTRON, width=1.2)
        c.circle(pts[-1], 0.11, color=GLOW, fill=GLOW, width=0.4)
        x = xs - 1.1
        c.text((x, y + up * (x - (x0 + x1) / 2) / (xs - (x0 + x1) / 2) + 0.03), f"{v} V", pos="above", gap=2)
