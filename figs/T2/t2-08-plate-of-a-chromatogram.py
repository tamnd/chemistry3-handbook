"""T2, Chapter 8, fig:eqs-plate-of-a-chromatogram. A tower with trays, and a tube whose plates are only computed."""

from _t2 import GREY
from _t2_08 import HEAVY, MAIN, MARK, page, rect, words

from chb.figlib import FULL, figure

import random


@figure("t2-08-plate-of-a-chromatogram", size=(FULL, 3.1), kind="drawing",
        alt="On the left a tower with six real trays and the word: count them. On the right a tube filled with grains, without any "
            "floor. Thin dashed lines beside it divide its length into six equal parts.")
def views(c):
    page(c, FULL, 3.1)
    words(c, 3.3, 7.35, "a tower")
    words(c, 9.3, 7.35, "a tube for chromatography")
    c.polygon([(2.1, 0.6), (4.5, 0.6), (4.5, 6.8), (2.1, 6.8)], fill=None, color="ink", width=1.4, layer=MAIN)
    for i in range(6):
        y = 1.0 + 0.95 * i
        a, b = (2.1, 4.1) if i % 2 else (2.5, 4.5)
        rect(c, a, y, b, y + 0.25, colour=None, fill=HEAVY, k=0.5)
        for j in range(8):
            c.segment((a + 0.25 * j, y), (a + 0.25 * j + 0.15, y), color="ink", width=2.0)
        words(c, 1.75, y + 0.12, str(6 - i))
    words(c, 4.8, 3.7, ["six trays:", "you can", "touch them"], pos="right")
    c.polygon([(8.7, 0.6), (9.9, 0.6), (9.9, 6.8), (8.7, 6.8)], fill=None, color="ink", width=1.4, layer=MAIN)
    rng = random.Random(3)
    for i in range(31):
        for j in range(6):
            c.circle((8.81 + 0.195 * j + rng.uniform(-0.03, 0.03), 0.71 + 0.2 * i + rng.uniform(-0.03, 0.03)), 0.085, fill="#E6E2D8", color=GREY, width=0.5)
    for i in range(1, 6):
        y = 0.6 + 6.2 / 6 * i
        c.segment((8.2, y), (10.4, y), color="ink", width=0.9, dash="dashed", layer=MARK)
    words(c, 10.7, 3.7, ["five lines: they", "stand on paper,", "not in the tube"], pos="right")
