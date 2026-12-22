"""F2, Chapter 5, fig:mak-what-stays-behind. The film on the wall of an emptied beaker, with the wall enlarged."""

import math

from _f2_05 import DEEP, STEEL, WATER

from chb.figlib import WIDE, figure
from chb.figlib import chem as ch


@figure("f2-05-what-stays-behind", size=(WIDE, 2.4), kind="apparatus",
        alt="A beaker after its solution was poured out. A film covers the lower part of the wall and the floor, and a small pool lies in the corner. A circle enlarges the wall: "
            "a layer of solution, 0.08 millimetres thick, lies on the glass.")
def stays(c):
    c.view(-4, 15.5, -0.5, 8.0)
    b = ch.glass.beaker(c, (0, 0), 100)
    r = b.outline[-1][0]
    area = math.pi * r * r + 2 * math.pi * r * 50 / (math.pi * r * r)
    thick = 10 * 0.5 / area
    assert abs(thick - 0.08) < 0.005, thick
    h = 50 / (math.pi * r * r)
    for s in (-1, 1):
        c.path([(s * r, h), (s * (r - 0.12), h - 0.3), (s * (r - 0.14), 0.5), (s * (r - (0.9 if s > 0 else 0.35)), 0.06), (s * (r - 0.25), 0.02), (s * r, 0.3)], closed=True, color=None, fill=DEEP)
    c.path([(-r + 0.3, 0.05), (r - 0.3, 0.05), (r - 0.3, 0.16), (-r + 0.3, 0.12)], closed=True, color=None, fill=DEEP)
    # the wall under a lens
    x, y, R = 10.2, 3.8, 3.2
    p = (r, 1.4)
    c.circle(p, 0.42, color=STEEL, width=0.8)
    for s in (-1, 1):
        c.segment((p[0] + 0.1, p[1] + s * 0.41), (x - 0.55 * R, y + s * 0.835 * R), color=STEEL, width=0.6)

    def part(x0, x1):
        """The part of the lens between two upright lines."""
        ys = [x0 + (x1 - x0) * k / 20 for k in range(21)]
        return [(u, y + math.sqrt(R * R - (u - x) ** 2)) for u in ys] + [(u, y - math.sqrt(R * R - (u - x) ** 2)) for u in reversed(ys)]

    c.path(part(x - 1.7, x + 0.5), closed=True, color=None, fill=DEEP)
    c.path(part(x + 0.5, x + 2.4), closed=True, color=None, fill="light")
    for u in (x - 1.7, x + 0.5):
        v = math.sqrt(R * R - (u - x) ** 2)
        c.segment((u, y - v), (u, y + v), color=WATER if u < x else "ink", width=0.9)
    c.circle((x, y), R, color=STEEL, width=1.0)
    c.text((x + 1.5, y - 0.9), "glass")
    c.arrow((x - 1.7, y + 0.6), (x + 0.5, y + 0.6), both=True, width=0.8)
    c.text((x - 0.6, y + 0.7), "0.08 mm", pos="above", gap=1)
    c.text((x + 3.4, y + 1.6), "solution", pos="right")
    c.segment((x + 3.35, y + 1.6), (x - 0.4, y - 0.6), color="muted", width=0.5)
