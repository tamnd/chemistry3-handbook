"""M2, Chapter 1, fig:cub-lab-sheet. The four fields of the home lab with drawn examples."""

import math
import random

from _m2_01 import FULL, NIGHT, W, body, page, panels, salt_grain, sugar_grain
from chb.figlib import figure

BOX = [(salt_grain(1, 0.9, 0.9, 0.05), 25), (salt_grain(1.15, 0.8, 0.9, 0.08), 60), (salt_grain(0.95, 0.95, 1.1, 0.03), 12), (salt_grain(1.1, 0.9, 0.7, 0.06), 75)]
BROKEN = [(salt_grain(1, 1, 1, 0.05, ((1, -0.8, 0.9), 0.38)), 20), (salt_grain(1.1, 0.9, 1, 0.05, ((-0.7, -1, 0.8), 0.40)), 10),
          (salt_grain(1, 1.1, 0.9, 0.05, ((0.2, -1, 0.9), 0.36)), 50), (salt_grain(1.1, 1, 1, 0.05, ((0.9, 0.1, 1), 0.40)), 30)]
OTHER = [(sugar_grain(0.9, 1.3, 0.7, 1.0), 20), (sugar_grain(1.0, 1.2, 0.7, 1.0), 100), (sugar_grain(0.8, 1.35, 0.6, 1.0), 60), (sugar_grain(0.95, 1.4, 0.7, 1.0), 150)]


def pebble(seed):
    """A worn grain: no face and no corner is left."""
    dice = random.Random(seed)
    a, b = dice.uniform(0.42, 0.5), dice.uniform(0.34, 0.42)
    p, q = dice.uniform(0, 6), dice.uniform(0.02, 0.05)
    return [((a + q * math.cos(3 * t + p)) * math.cos(t), (b + q * math.sin(2 * t + p)) * math.sin(t)) for t in (2 * math.pi * k / 60 for k in range(60))]


@figure("m2-01-lab-sorted-grains", size=(FULL, 1.9), kind="drawing",
        alt="Four dark fields with four drawn grains in each. Box: grains with right angles. Broken box: boxes with a piece cut off. Other angles: flat grains with slanted corners. Not clear: round grains without a corner.")
def f(c):
    page(c, FULL, 1.9)
    w = (W - 0.1) / 4
    x = panels(c, [0.05 + w * k for k in range(5)], 0.1, 4.2, ("box", "broken box", "other angles", "not clear"))
    for i, m in enumerate(x):
        c.rounded_rect(m - w / 2 + 0.12, 0.18, m + w / 2 - 0.12, 4.12, 0.08, fill=NIGHT, color=NIGHT, width=0.5)
        for k in range(4):
            p = (m + (-0.72, 0.72)[k % 2], (3.1, 1.15)[k // 2] + (0, 0.08, 0.08, 0)[k])
            if i == 3:
                c.polygon([(p[0] + 1.1 * a, p[1] + 1.1 * b) for a, b in pebble(k)], fill="#CBD5E1", color="#6B7280", width=0.6)
                c.polygon([(p[0] - 0.1 + 0.55 * a, p[1] + 0.1 + 0.5 * b) for a, b in pebble(k)], fill="#E5E7EB", color="#E5E7EB", width=0.3)
            else:
                planes, spin = (BOX, BROKEN, OTHER)[i][k]
                body(c, p, planes, 0.88, spin, colour="#F1F5F9" if i < 2 else "#FAF5E6")
