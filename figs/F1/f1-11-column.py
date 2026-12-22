"""F1, Chapter 11, fig:cha-column. Two dyes on a strip after 25, 100 and 400 steps; each molecule moves or sits by chance."""

import math
import random

from _f1_11 import HEAVY, LIGHT
from _f1_11e import SLOW, SWIFT

from chb.figlib import FULL, figure, tint

SEED, EACH = 2, 70


@figure("f1-11-column", size=(FULL, 2.4), kind="particles",
        alt="Three strips, one below the other, with 70 blue and 70 red dots each. After 25 steps both colours are one heap near the start. After 100 steps "
            "the red ones trail a little. After 400 steps there are two clouds with a thin seam between them.")
def column(c):
    rng, scale, high = random.Random(SEED), 0.058, 1.05
    for row, steps in enumerate((25, 100, 400)):
        y = -1.6 * row
        c.polygon([(0, y), (240 * scale, y), (240 * scale, y + high), (0, y + high)], fill=tint(LIGHT, 0.95), color="muted", width=0.8)
        c.text((-0.2, y + high / 2), f"{steps} steps", pos="left", gap=0)
        for share, color in ((SWIFT, LIGHT), (SLOW, HEAVY)):
            ways = [sum(rng.random() < share for _ in range(steps)) for _ in range(EACH)]
            mean, sigma = steps * share, math.sqrt(steps * share * (1 - share))
            assert abs(sum(ways) / EACH - mean) < 3 * sigma / math.sqrt(EACH) and max(ways) < 238
            for w in ways:
                c.circle((w * scale, y + rng.uniform(0.12, high - 0.12)), 0.055, fill=color, color="none", width=0)
            c.segment((mean * scale, y - 0.02), (mean * scale, y - 0.16), color=color, width=1.6)
    c.arrow((0, -3.75), (240 * scale, -3.75), color="ink", width=0.9)
    c.text((240 * scale, -4.05), "way of the molecules", pos="left", gap=0)
