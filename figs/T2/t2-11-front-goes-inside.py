"""T2, Chapter 11, fig:scd-front-goes-inside. A bed of sand in three moments: threads of water reach the surface, the front sinks, vapour
climbs through dry sand."""

import math

from _t2 import BACK, GREY, HEAT, MARK, WATER, page, tint, words
from _t2_01 import rect
from _t2_11 import bed, grains
from chb.figlib import FULL, figure


@figure("t2-11-front-goes-inside", size=(FULL, 3.0), kind="three-views",
        alt="Three upright cuts through sand. In the first the water reaches the top in threads between the grains. In the second "
            "the top has less water, but threads still reach it. In the third the upper part is dry, and vapour climbs through it.")
def views(c):
    page(c, FULL, 3.0)
    for x0, low, reach_, name in ((0.5, 4.6, 5.35, "the threads hold"), (4.85, 3.5, 5.35, "emptier, and still wet above"), (9.2, 2.7, 3.7, "the threads are torn")):
        x1 = x0 + 3.75
        middles = bed(x0, 0.95, x1, 5.4, 0.2, seed=7)
        rect(c, x0, 0.95, x1, low, colour=None, fill=WATER, k=0.35, width=0, layer=BACK)
        for i in range(7):
            x = x0 + 0.3 + 0.53 * i
            c.path([(x + 0.09 * math.sin(5 * y + i), y) for y in [low - 0.1 + (reach_ - low + 0.1) * k / 12 for k in range(13)]], color=tint(WATER, 0.35), width=2.4, layer=BACK)
        grains(c, middles, 0.2, k=0.6)
        c.path([(x0, 5.7), (x0, 0.95), (x1, 0.95), (x1, 5.7)], color="ink", width=1.3)
        words(c, (x0 + x1) / 2, 0.5, name)
        for i in range(3):
            x = x0 + 0.75 + 1.1 * i
            c.path([(x + 0.06 * math.sin(2 * math.pi * k / 10), (5.6 if low > 3 else 3.9) + k * (0.05 if low > 3 else 0.115)) for k in range(21)], color=HEAT if low < 0 else GREY, width=1.2, arrow="->", layer=MARK)
        words(c, (x0 + x1) / 2, 7.1, {4.6: "fast", 3.5: "just as fast", 2.7: "slow"}[low], colour="mutedtext")
