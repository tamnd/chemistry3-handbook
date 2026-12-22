"""F2, Chapter 1, fig:rsk-three-views. Water in hot oil in three views."""

import math
import random

from _f2_01 import HOT, OIL, WATER, bend, gas, pan, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch


@figure("f2-01-three-views-hot-oil", size=(FULL, 2.3), panels=3, kind="three-views",
        alt="Three views. What you see: a pan with hot oil on a flame, and drops of oil that fly up. What the particles do: water molecules leave a drop and fly "
            "apart in a bubble under the oil. What the symbols say: liquid water becomes gaseous water, 1 millilitre becomes 1700 millilitres.")
def three_views(see, do, symbols):
    ch.three_views(see, do, symbols, 8.4)
    gas(see, 5, 0.9, 4.6, n=0, on=False)
    for i in range(7):
        u = 3.1 + 0.63 * i
        see.path([(u - 0.2, 1.3), (u - 0.22, 1.7), (u, 2.3), (u + 0.22, 1.7), (u + 0.2, 1.3)], closed=True, fill="#E07A1F", color=None)
    pan(see, 5, 2.6, w=6.4, h=1.8, side=0, oil=0.62)
    r = random.Random(4)
    for x, y in ((2.7, 5.2), (3.9, 6.6), (5.0, 5.5), (6.0, 7.1), (7.0, 5.4), (4.6, 7.6)):
        see.circle((x, y), 0.17, fill=tint(OIL, 0.3), color=OIL, width=0.6)
        d = 0.5 * (x - 5) / 2
        bend(see, (x + 0.2 * d, y + 0.25), (x + d, y + 0.95), 0, HOT, 1.0)
    do.polygon([(0.1, 0.1), (9.9, 0.1), (9.9, 8.3), (0.1, 8.3)], fill=tint(OIL, 0.68), color=None)
    do.circle((5, 4.1), 3.7, fill="white", color=OIL, width=0.7)
    for x, y in [(3.1 + 0.62 * i, 0.98) for i in range(7)] + [(3.4 + 0.62 * i, 1.55) for i in range(6)]:
        ch.molecule(do, (x, y), "H2O", r=0.29, turn=r.uniform(0, 360), show="none")
    for i in range(9):
        t, q = i * 2.39996 + 0.7, 2.7 * math.sqrt((i + 0.6) / 9)
        p = (5 + q * math.cos(t), 5.2 + 0.78 * q * math.sin(t))
        ch.molecule(do, p, "H2O", r=0.29, turn=r.uniform(0, 360), show="none")
    symbols.label((5, 6.6), ch.equation({"H2O": 1}, {"H2O": 1}).replace("O}", "O(l)}", 1)[:-1] + "(g)}", pos="center", gap=0)
    for y, line, colour in ((4.6, "1 mL", WATER), (2.4, "1700 mL", HOT)):
        symbols.text((5, y), line, gap=0, color=colour)
    symbols.arrow((5, 4.1), (5, 2.95), width=1.2)
    symbols.text((5, 1.2), "at 100 °C", gap=0, size="small")
