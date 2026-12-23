"""S13, Chapter 12, fig:dec-lab-coins-on-a-tray. The place of work: cup, towel, tray, and the row for the counts."""

import random

from _s13 import page
from _s13_12 import ALPHA, GONE, LIVE, tint

from chb.figlib import FULL, figure

HEADS = 11                              # one throw, made up: 11 heads and 9 tails


@figure("s13-12-lab-coins-on-a-tray", size=(FULL, 2.9), kind="drawing",
        alt="On the left a cup is held low over a tray with a towel, and coins fall out of it, from about 10 centimetres. On the right "
            "the tray from above, with 11 coins that show heads and 9 that show tails. Below, a row of six boxes for the counts. In "
            "the first one stands 20.")
def tray(c):
    page(c, FULL, 2.9)
    # from the side
    c.segment((0.3, 2.45), (5.9, 2.45), color="ink", width=1.2)
    c.rounded_rect(0.9, 2.47, 5.3, 2.75, 0.06, color="ink", width=0.9, fill="#D6D3D1")
    c.rounded_rect(1.1, 2.75, 5.1, 2.98, 0.08, color=LIVE, width=0.8, fill=tint(LIVE, 0.8))
    c.path([(2.0, 5.75), (3.35, 6.35), (3.95, 5.15), (3.05, 4.75)], closed=True, color="ink", width=1.1, fill="#F5F5F4")
    for x, y, w in ((3.72, 4.6, 0.3), (3.95, 4.1, 0.24), (3.5, 3.75, 0.3), (3.9, 3.45, 0.27), (3.35, 3.15, 0.3)):
        c.rounded_rect(x - w / 2, y - 0.05, x + w / 2, y + 0.05, 0.04, color="ink", width=0.6, fill="#E7C27D")
    c.arrow((4.75, 3.95), (4.75, 5.0), color="muted", width=0.7)
    c.arrow((4.75, 4.05), (4.75, 3.0), color="muted", width=0.7)
    c.text((4.85, 4.0), "10 cm", pos="right", size="footnotesize")
    c.text((1.3, 6.75), "cup", pos="right", size="footnotesize")
    c.segment((1.9, 6.6), (2.4, 6.0), color="muted", width=0.6)
    c.text((0.35, 3.75), "towel", pos="right", size="footnotesize")
    c.segment((1.0, 3.55), (1.5, 2.95), color="muted", width=0.6)
    # from above
    c.rounded_rect(6.9, 2.45, 13.1, 6.5, 0.2, color="ink", width=1.0, fill="#D6D3D1")
    c.rounded_rect(7.1, 2.65, 12.9, 6.3, 0.12, color=LIVE, width=0.8, fill=tint(LIVE, 0.88))
    dice = random.Random(4)
    side = ["H"] * HEADS + ["T"] * (20 - HEADS)
    dice.shuffle(side)
    for k, s in enumerate(side):
        x = 7.75 + 1.12 * (k % 5) + dice.uniform(-0.2, 0.2)
        y = 5.8 - 0.88 * (k // 5) + dice.uniform(-0.12, 0.12)
        c.circle((x, y), 0.33, color="ink", width=0.8, fill="#E7C27D" if s == "T" else "white")
        c.text((x, y), s, size="footnotesize")
    c.text((10.0, 6.9), "H, heads: take away. T, tails: throw again", size="footnotesize")
    # the row of counts
    for k in range(6):
        x = 2.6 + 1.75 * k
        c.rounded_rect(x - 0.65, 0.95, x + 0.65, 1.75, 0.08, color=ALPHA if k == 0 else GONE, width=1.0, fill="white")
        c.text((x, 0.55), "start" if k == 0 else f"throw {k}", size="footnotesize")
    c.text((2.6, 1.35), "20")
    c.text((0.3, 1.35), "left:", pos="right")
