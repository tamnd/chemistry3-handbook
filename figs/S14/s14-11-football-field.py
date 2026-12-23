"""S14, Chapter 11, fig:gia-football-field. One layer of carbon over a football field, and a sheet of paper."""

import math

from _s14_11 import LONE, MARK, STRUT, page, tint

from chb.figlib import FULL, figure

FIELD = 105 * 68
assert round(FIELD * 0.76e-3, 1) == 5.4 and round(0.210 * 0.297 * 80, 1) == 5.0       # a sheet A4 with 80 g on each square metre


@figure("s14-11-football-field", size=(FULL, 2.1), kind="drawing",
        alt="Left: a football field seen at an angle, 105 m by 68 m, with a thin grey net over it, 5.4 g. Right: one sheet of paper, 5 g. Between them stands: as heavy as.")
def football_field(c):
    page(c, FULL, 2.1)

    def at(x, y):                                   # metres of the field, seen at an angle
        t = y / 68
        return 0.35 + 0.072 * x * (1 - 0.2 * t) + 0.76 * t, 1.35 + 0.052 * y * (1 - 0.12 * t)

    def lines(pts, closed=False):
        c.path([at(*p) for p in pts], color="white", width=1.2, closed=closed)

    c.polygon([at(-3, -3), at(108, -3), at(108, 71), at(-3, 71)], fill="#7FB069", color="#4F7A3A", width=0.8)
    lines([(0, 0), (105, 0), (105, 68), (0, 68)], True)
    lines([(52.5, 0), (52.5, 68)])
    lines([(52.5 + 9.15 * math.cos(2 * math.pi * k / 48), 34 + 9.15 * math.sin(2 * math.pi * k / 48)) for k in range(48)], True)
    for a, s in ((0, 1), (105, -1)):
        lines([(a, 13.84), (a + 16.5 * s, 13.84), (a + 16.5 * s, 54.16), (a, 54.16)])
        lines([(a, 24.84), (a + 5.5 * s, 24.84), (a + 5.5 * s, 43.16), (a, 43.16)])
    b = 5.4                                         # the net over the field, far too large
    w = b * 3 ** 0.5
    for j in range(9):
        for i in range(13):
            x, y = i * w + (w / 2 if j % 2 else 0), 1.5 * b * j
            for q in ((x, y + b), (x + w / 2, y - b / 2), (x - w / 2, y - b / 2)):
                if all(0 <= p[0] <= 105 and 0 <= p[1] <= 68 for p in ((x, y), q)):
                    c.segment(at(x, y), at(*q), color="#30363D", width=0.55)
    c.text((4.3, 0.85), STRUT + "105 m")
    c.text((8.0, 2.9), STRUT + "68 m", pos="right")
    c.text((4.3, 0.3), STRUT + "one layer over the field: 5.4 g", color=MARK)
    c.polygon([(10.6, 1.35), (12.3, 1.35), (12.3, 3.75), (10.6, 3.75)], fill=tint("#B45309", 0.94), color="ink", width=1.0)
    c.text((11.45, 0.85), STRUT + "a sheet of paper")
    c.text((11.45, 0.3), STRUT + "5 g", color=LONE)
