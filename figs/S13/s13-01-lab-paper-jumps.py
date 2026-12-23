"""S13, Chapter 1, fig:ray-lab-paper. The table of the home lab: a balloon 3 cm over a tray with bits of paper."""

import math

from _s13_01 import IRON, WIDE, balloon, figure, page, tint
from chb.figlib import physics as ph

HANG = [(-0.75, 200), (-0.42, 20), (-0.12, 50), (0.3, 5), (0.62, 70)]
FLAT = [(1.7 + 0.47 * k, 0.86 + 0.13 * (k % 2)) for k in range(10)]


def bit(c, x, y, a, s=0.13):
    t = math.radians(a)
    c.path([(x + s * math.cos(t + math.pi * k / 2), y + s * math.sin(t + math.pi * k / 2)) for k in range(4)], closed=True, color="ink",
           width=0.7, fill="white")


@figure("s13-01-lab-paper-jumps", size=(WIDE, 2.3), kind="apparatus",
        alt="A balloon hangs over a flat tray with small squares of paper. A few squares stick to the lower side of the balloon. A strip of "
            "card stands beside it on the tray, with a mark at a height of 3 centimetres that reaches to the lower side of the balloon.")
def table(c):
    page(c, WIDE, 2.3)
    c.path([(1.1, 1.05), (7.9, 1.05), (7.7, 0.62), (1.3, 0.62)], closed=True, color="ink", width=0.8, fill=tint(IRON, 0.72))
    for k, (x, y) in enumerate(FLAT):
        bit(c, x, y, 45 + 17 * k, 0.12)
    x, y, r = 4.3, 4.0, 1.15
    balloon(c, x, y, r, string=0.5, up=-1)
    for u, a in HANG:
        v = -math.sqrt(1 - (u / r) ** 2) if abs(u) < r else 0
        bit(c, x + u, y + 1.12 * r * v - 0.13, a)
    low = y - 1.12 * r
    c.rounded_rect(6.45, 1.0, 6.95, 4.0, 0.03, color="ink", width=0.8, fill="white")
    c.segment((6.45, low), (6.95, low), color="ink", width=1.4)
    c.segment((x + 0.5, low), (6.4, low), color="muted", width=0.7, dash="dashed")
    ph.dimension(c, (7.3, low), (7.3, 1.0), r"3\ \text{cm}", ext=False)
    c.text((1.1, 0.85), "tray", pos="left", gap=5)
    c.text((7.05, 3.7), "strip of card", pos="right", gap=3)
    c.text((x - 1.2, 2.95), "bits that hang", pos="left", gap=3)
