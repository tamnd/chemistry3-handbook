"""F2, Chapter 1, fig:rsk-drop-under-the-oil. Water under hot oil, before and after it boils. The same twelve molecules in both boxes."""

import math
import random

from _f2_01 import HOT, OIL, bend, tint, words

from chb.figlib import WIDE, figure
from chb.figlib import chem as ch

N = 12


def vessel(c):
    c.path([(0, 6.0), (0, 0), (8, 0), (8, 6.0)], width=1.8)


@figure("f2-01-drop-under-the-oil", size=(WIDE, 2.5), panels=2, kind="particles",
        alt="Two boxes with oil. A: twelve water molecules lie close together in a flat drop on the hot ground, under the oil. B: the same twelve molecules "
            "are far apart in a large bubble. The bubble lifts the oil to the rim, and drops of oil fly out.")
def drop_under_oil(a, b):
    for c, cap in ((a, "a drop of water, under the oil"), (b, "the same water, as steam")):
        c.view(-0.6, 8.6, -1.0, 8.2)
        c.caption = cap
        for x in (1.2, 3.1, 4.9, 6.8):
            bend(c, (x, -0.95), (x, -0.2), 0, HOT, 1.3)
    a.polygon([(0.07, 0.07), (7.93, 0.07), (7.93, 3.6), (0.07, 3.6)], fill=tint(OIL, 0.6), color=None)
    vessel(a)
    a.path([(4 + 2.3 * math.cos(t), 0.1 + 1.45 * max(0, math.sin(t)) ** 0.7) for t in [i * math.pi / 40 for i in range(41)]],
           closed=True, fill="white", color=None)
    places = [(2.3 + 0.68 * i, 0.42) for i in range(6)] + [(2.65 + 0.68 * i, 1.0) for i in range(5)] + [(4.0, 1.4)]
    r = random.Random(3)
    for p in places:
        ch.molecule(a, p, "H2O", r=0.27, turn=r.uniform(0, 360), show="none")
    words(a, 6.9, 2.9, "oil", size="small")
    b.path([(0.07, 0.07), (7.93, 0.07), (7.93, 5.8), (6.6, 6.5), (5.2, 6.15), (4.0, 6.9), (2.7, 6.2), (1.4, 6.55), (0.07, 5.8)], closed=True, smooth=False,
           fill=tint(OIL, 0.6), color=None)
    b.circle((4, 2.75), 2.62, fill="white", color=OIL, width=0.8)
    vessel(b)
    for i in range(N):
        t, q = i * 2.39996, 2.2 * math.sqrt((i + 0.5) / N)
        ch.molecule(b, (4 + q * math.cos(t), 2.75 + q * math.sin(t)), "H2O", r=0.27, turn=r.uniform(0, 360), show="none")
    for x, y, u, v in ((1.2, 7.1, -0.5, 0.75), (3.0, 7.4, -0.2, 0.75), (5.0, 7.4, 0.25, 0.75), (6.9, 7.1, 0.55, 0.7)):
        b.circle((x, y), 0.16, fill=tint(OIL, 0.3), color=OIL, width=0.6)
        bend(b, (x + 0.25 * u, y + 0.25 * v), (x + u, y + v), 0, HOT, 1.1)
