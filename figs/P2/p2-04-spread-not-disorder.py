"""P2, Chapter 4, fig:why-spread-not-disorder. What looks untidy against what entropy counts."""

import math
import random

from _p2_04 import SURR, blocks, ways

from chb.figlib import FULL, figure, tint

assert (ways(6, 2), ways(6, 3)) == (21, 56)
K_B = 1.380649e-23
assert f"{K_B * 20 * math.log(1e6):.1e}" == "3.8e-21" and f"{1e-6 / 293.15:.1e}" == "3.4e-09"


def desk(c, x, y, tidy):
    c.path([(x, y), (x + 5.2, y), (x + 5.2, y + 3.4), (x, y + 3.4)], closed=True, color="muted", width=0.8, fill=tint("#92400E", 0.86))
    rng = random.Random(11)
    for i in range(8):
        w, h = 0.72, 0.96
        if tidy:
            cx, cy, a = x + 0.8 + 1.2 * (i % 4), y + 1.0 + 1.4 * (i // 4), 0.0
        else:
            cx, cy, a = x + rng.uniform(0.75, 4.4), y + rng.uniform(0.7, 2.7), rng.uniform(0, math.pi)
        p = [(cx + dx * math.cos(a) - dy * math.sin(a), cy + dx * math.sin(a) + dy * math.cos(a))
             for dx, dy in ((-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2))]
        c.path(p, closed=True, color="ink", width=0.6, fill="white")
        for s in (-0.22, 0, 0.22):
            c.segment((cx - 0.22 * math.cos(a) - s * math.sin(a), cy - 0.22 * math.sin(a) + s * math.cos(a)),
                      (cx + 0.22 * math.cos(a) - s * math.sin(a), cy + 0.22 * math.sin(a) + s * math.cos(a)), color="muted", width=0.5)


@figure("p2-04-spread-not-disorder", size=(FULL, 2.0), panels=2, ratios=(6, 4), aspect="equal", share=False, kind="drawing",
        alt="Left, a desk with eight sheets of paper in rows and the same desk with the sheets in a heap: nearly the same "
            "entropy. Right, a solid of six places with two packets of energy, 21 ways, and with three packets, 56 ways.")
def spread(a, b):
    a.view(-0.2, 11.6, -1.1, 4.0)
    desk(a, 0, 0, True)
    desk(a, 6.2, 0, False)
    a.text((5.7, -0.6), "nearly the same entropy", pos="center")
    b.view(-0.4, 7.6, -1.1, 4.0)
    blocks(b, 0.0, 2.7, [0, 1, 0, 1, 0, 0], SURR, cols=3)
    blocks(b, 4.2, 2.7, [0, 2, 0, 0, 0, 1], SURR, cols=3)
    b.text((1.5, 0.15), "21 ways", pos="center")
    b.text((5.7, 0.15), "56 ways", pos="center")
    b.text((1.5, 3.25), "two packets", pos="center", color="muted")
    b.text((5.7, 3.25), "three packets", pos="center", color="muted")
    b.text((3.6, -0.6), "not the same entropy", pos="center")
    a.caption, b.caption = "what you see", "what entropy counts"
