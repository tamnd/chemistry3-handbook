"""F2, Chapter 8, fig:dis-why-two-layers. The border between water and hexane: water holds water, and hexane is left over."""

import math
import random

from _f2_08 import WATER, note, tint
from _f2_08_funnel import OIL

from chb.figlib import WIDE, figure
from chb.figlib import chem as ch


@figure("f2-08-why-two-layers", size=(WIDE, 2.9), kind="particles",
        alt="A box in two halves. Below, molecules of water lie close together with dashed lines between neighbours. Above, zigzag chains of hexane lie side by side with no such lines. "
            "One molecule of water is in the upper half, with no partner near it.")
def border(c):
    c.view(-0.4, 17.6, -0.4, 10.6)
    c.path([(0, 0), (12, 0), (12, 5), (0, 5)], closed=True, color=None, fill=tint(WATER, 0.86))
    c.path([(0, 5), (12, 5), (12, 10), (0, 10)], closed=True, color=None, fill=OIL)
    c.path([(0, 0), (12, 0), (12, 10), (0, 10)], closed=True, width=1.0)
    rng = random.Random(8)
    spots = [(0.95 + 1.45 * i + (0.7 if j % 2 else 0) + rng.uniform(-0.12, 0.12), 0.85 + 1.25 * j + rng.uniform(-0.1, 0.1)) for j in range(4) for i in range(8) if not (j % 2 and i == 7)]
    for k, p in enumerate(spots):
        for q in spots[k + 1:]:
            if math.dist(p, q) < 1.6:
                c.segment(p, q, color=WATER, width=0.9, dash="dashed")
    lost = (10.4, 7.55)
    for p in [*spots, lost]:
        ch.molecule(c, p, "H2O", r=0.4, turn=rng.uniform(0, 360))
    c.circle(lost, 0.95, color="accent", width=1.2)
    for x, y in ((0.7, 5.8), (0.7, 7.4), (4.9, 7.5), (0.7, 9.0), (4.6, 5.8), (4.3, 9.1), (8.3, 5.9), (8.2, 9.0)):
        c.path([(x + 0.62 * i, y + (0.36 if i % 2 else 0)) for i in range(6)], color="ink", width=1.8)
        for i in range(6):
            c.circle((x + 0.62 * i, y + (0.36 if i % 2 else 0)), 0.17, fill="ink", color="ink", width=0.3)
    note(c, (12.6, 7.6), "a stranger", (11.35, 7.55), color="accent")
    c.text((12.6, 9.2), "hexane", pos="right")
    c.text((12.6, 2.4), "water", pos="right")
