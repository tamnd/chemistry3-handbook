"""F2, Chapter 8, fig:dis-receiver-in-the-cold. The end of a still for a liquid that boils low: ice, and a hose that takes the last vapour into the hood."""

import math
import random

from _f2_08 import GOOD, STEEL, WATER, falling, note, tint

from chb.figlib import WIDE, figure
from chb.figlib import chem as ch


@figure("f2-08-receiver-in-the-cold", size=(WIDE, 2.7), kind="apparatus",
        alt="A receiver stands in a bowl of ice and water. The end of the condenser goes into its neck through a collar with a side tube, and a hose leads from the side tube away to the hood.")
def cold(c):
    c.view(-9.5, 13.0, -1.6, 15.0)
    c.path([(-5.6, -0.8), (5.6, -0.8), (5.6, 4.2), (-5.6, 4.2)], closed=True, color=None, fill=tint(WATER, 0.8))
    rng = random.Random(3)
    for _ in range(60):
        x, y = rng.uniform(-5.0, 5.0), rng.uniform(-0.2, 4.1)
        if abs(x) > 3.5 - 0.42 * max(y, 0):
            t = rng.uniform(0, 1.5)
            c.path([(x + 0.5 * math.cos(t + k * math.pi / 2), y + 0.5 * math.sin(t + k * math.pi / 2)) for k in range(4)], closed=True, fill="white", color=WATER, width=0.5)
    c.path([(-5.9, 5.2), (-5.6, 4.9), (-5.6, -0.8), (5.6, -0.8), (5.6, 4.9), (5.9, 5.2)], width=1.1)
    f = ch.glass.conical_flask(c, (0, -0.6), 100, liquid=22, colour=WATER)
    y = f.port("mouth")[1]
    c.path([(-0.5, 14.6), (-0.5, y - 1.0), (0.5, y - 1.0), (0.5, 14.6)], closed=True, color=None, fill="white")
    c.path([(-1.35, y - 0.6), (1.35, y - 0.6), (1.35, y + 1.9), (-1.35, y + 1.9)], closed=True, fill=tint(STEEL, 0.75), width=0.8)
    c.path([(-0.5, 14.6), (-0.5, y - 1.0)], width=1.0)
    c.path([(0.5, 14.6), (0.5, y - 1.0)], width=1.0)
    c.path([(1.35, y + 0.9), (2.6, y + 0.9), (4.4, y + 2.4), (6.4, y + 4.2)], width=2.6, color=STEEL, smooth=True, arrow="->")
    c.text((6.7, y + 4.3), "to the hood", pos="right", color=GOOD)
    falling(c, (0, y - 2.0), r=0.25, fill=WATER)
    note(c, (7.0, 2.0), "ice", (5.0, 2.0))
    note(c, (-2.6, 13.2), "from the condenser", (-0.6, 13.2), pos="left")
