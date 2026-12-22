"""F2, Chapter 7, fig:cry-displace. A wash on a suction filter: the clean liquid pushes the mother liquor out of the cake."""

import random

from _f2_07 import PAPER, PUSH, STEEL, WATER, falling, tint
from _f2_07_clean import plate_crystal

from chb.figlib import FULL, figure

OLD, NEW = "#C9A15E", "#CFE3F0"


@figure("f2-07-displace-not-dissolve", size=(FULL, 2.4), panels=3, cols=3, kind="apparatus",
        alt="Three pictures of the cup of a suction funnel with a thick layer of crystals on its plate. In the first the space between the crystals is full of brown liquid. In the second a layer of "
            "clear liquid stands on top of it. In the third the clear liquid fills the upper part of the layer, the brown liquid only the lower part, and brown drops fall below the plate.")
def displace(a, b, c):
    rnd = random.Random(6)
    bed = [(-3.1 + 0.62 * i + 0.3 * (j % 2), 0.42 + 0.44 * j, rnd.uniform(-28, 28)) for j in range(8) for i in range(11)]
    for k, (panel, top, front) in enumerate(((a, 0.0, 3.8), (b, 1.9, 3.8), (c, 0.4, 1.4))):
        panel.view(-4.9, 4.9, -4.2, 7.6)
        panel.path([(-3.5, 0.15), (3.5, 0.15), (3.5, front), (-3.5, front)], closed=True, color=None, fill=tint(OLD, 0.15))
        if front < 3.8 + top:
            panel.path([(-3.5, front), (3.5, front), (3.5, 3.8 + top), (-3.5, 3.8 + top)], closed=True, color=None, fill=NEW)
            panel.segment((-3.5, 3.8 + top), (3.5, 3.8 + top), color=WATER, width=0.8)
        for x, y, turn in bed:
            if x < 3.2:
                plate_crystal(panel, (x, y), 0.31, turn, fill=0.82)
        for s in (-1, 1):
            panel.path([(s * 3.5, 6.8), (s * 3.5, -0.5), (s * 0.8, -1.9), (s * 0.7, -3.9)], color=STEEL, width=1.4)
        panel.segment((-3.5, -0.05), (3.5, -0.05), color=STEEL, width=2.2, dash="dotted")
        panel.segment((-3.4, 0.12), (3.4, 0.12), color=PAPER, width=1.4)
        if k == 2:
            panel.arrow((0, 6.9), (0, 4.6), color=PUSH, width=1.8)
        if k != 1:
            for x, y in (((-1.6, -0.6), (0.2, -1.3), (1.4, -0.65), (0.0, -2.6)) if k == 2 else ((0.0, -2.4),)):
                falling(panel, (x, y), 0.2, "#9A7430")
