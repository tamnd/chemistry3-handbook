"""M3, Chapter 13. The same eight polymer chains before and after three cuts each."""

import math
import random

from _m3 import CRACK, MARK, POLYMER, page, panel, says
from _m3_13 import chain

from chb.figlib import FULL, figure


@figure("m3-13-chain-that-gets-cut", size=(FULL, 3.0), kind="drawing",
        alt="Two cards side by side. On the left eight long wavy green chains lie one above the other and run from one side to the "
            "other. On the right are the same eight chains, each cut at three places marked in red, so that only short pieces are "
            "left.")
def views(c):
    page(c, FULL, 3.0)
    rnd = random.Random(13)
    for x0, title, cutted in ((0.4, "new", False), (6.95, "after years in light and air", True)):
        panel(c, x0, 0.95, x0 + 6.1, 7.2, title, colour=POLYMER)
        for k in range(8):
            cuts = sorted(((i + rnd.uniform(0.15, 0.85)) / 3.0 for i in range(3))) if cutted else ()
            y = 1.6 + 0.65 * k
            chain(c, x0 + 0.4, y, 5.3, amp=0.15, waves=6, phase=0.9 * k, cut=cuts)
            for t in cuts:
                c.circle((x0 + 0.4 + 5.3 * t, y + 0.15 * math.sin(2 * math.pi * 6 * t + 0.9 * k)), 0.1, fill="#ffffff", color=CRACK, width=1.4, layer=MARK)
    says(c, 13.2, 0.4, "invented cuts, three for each chain")
