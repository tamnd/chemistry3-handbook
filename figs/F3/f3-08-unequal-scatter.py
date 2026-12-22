"""F3, Chapter 8, fig:two-unequal-scatter. Four readings with a large scatter and twelve with a small one, simulated."""

import math
import random

from _f3_08 import AIR, GAP, MADE, deviation, gap_of, mean

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

rng = random.Random(30)
FEW = [rng.gauss(0, 10) for _ in range(4)]
MANY = [rng.gauss(0, 2) for _ in range(12)]
OWN = gap_of(MANY, FEW)[1]
COMMON = math.sqrt((3 * deviation(FEW) ** 2 + 11 * deviation(MANY) ** 2) / 14) * math.sqrt(1 / 4 + 1 / 12)
assert 1.5 < OWN / COMMON < 2.2 and max(map(abs, FEW + MANY)) < 22


@figure("f3-08-unequal-scatter", size=(WIDE, 1.9), aspect="auto", kind="graph",
        alt="Four dots spread widely and twelve dots close together, on one axis. Below them two bars for the uncertainty of the "
            "gap. The bar from the two scatters by themselves is about twice as long as the bar from one common s.")
def unequal_scatter(c):
    f = ph.Frame(c, (-34, 23), (0, 5))
    for y, g, colour, words in ((4.4, FEW, MADE, "new method, 4"), (3.3, MANY, AIR, "old method, 12")):
        c.text(f(-17, y), words, pos="left", color=colour)
        c.segment(f(-16, y), f(22, y), color="muted", width=0.4)
        for v in g:
            c.point(f(v, y), color=colour, r=2.0)
        c.path([f(mean(g), y - 0.4), f(mean(g), y + 0.4)], color=colour, width=1.4)
    for y, u, words in ((1.7, OWN, "$u$ from two scatters"), (0.6, COMMON, "$u$ from one common $s$")):
        c.text(f(-17, y), words, pos="left", color=GAP)
        c.segment(f(-16, y), f(-16 + u, y), color=GAP, width=4.0)
