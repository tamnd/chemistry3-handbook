"""E1, Chapter 6, fig:pan-problem-four. Four small drops from the side on squared paper."""

import math

from _e1 import WATER, page
from _e1_06 import STEEL, quad, tint

from chb.figlib import BACK, FILL, FULL, figure

DROPS = (("A", 4.0, 0.5), ("B", 2.5, 1.5), ("C", 3.5, 1.0), ("D", 2.0, 1.75))        # width and height in mm
S = 0.6                                                                                  # cm for a millimetre
READ = [round(2 * math.degrees(math.atan(2 * h / w))) for _, w, h in DROPS]
assert READ == [28, 100, 59, 121]


@figure("e1-06-problem-four-surfaces", size=(FULL, 1.75), kind="drawing",
        alt="Four drops from the side on squared paper whose squares are half a millimetre wide. Drop A is 8 squares wide and 1 high, B is 5 wide and 3 high, "
            "C is 7 wide and 2 high, D is 4 squares wide at its foot and 3.5 high, and it is wider above the foot.")
def four(c):
    page(c, FULL, 1.75)
    y, s = 1.0, S / 2
    for k in range(45):
        c.segment((0.13 + k * s, y), (0.13 + k * s, y + 10 * s), color="light", width=0.5, layer=BACK)
    for k in range(11):
        c.segment((0.13, y + k * s), (0.13 + 44 * s, y + k * s), color="light", width=0.5, layer=BACK)
    quad(c, 0.13, y - 0.16, 0.13 + 44 * s, y, color=None, fill=tint(STEEL, 0.5), layer=FILL)
    for (name, w, h), m in zip(DROPS, (6, 17.5, 27.5, 38), strict=True):
        x = 0.13 + m * s
        r = (w * w / 4 + h * h) / (2 * h)
        half = math.degrees(2 * math.atan(2 * h / w))
        pts = [(x + S * r * math.sin(math.radians(a)), y + S * (h - r + r * math.cos(math.radians(a)))) for a in [-half + half * q / 40 for q in range(81)]]
        c.path(pts, closed=True, color=WATER, width=1.1, fill=tint(WATER, 0.75), layer=FILL)
        c.text((x, 0.42), name, pos="center")
