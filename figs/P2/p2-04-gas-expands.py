"""P2, Chapter 4, fig:why-gas-expands. Forty particles that do not meet, before and after the wall goes away."""

import math
import random

from _p2_04 import SURR  # noqa: F401  (the checks of the numbers)

from chb.figlib import BACK, FULL, figure

N, L, H = 40, 2.0, 1.6                                 # the box is L wide and H high
TIMES = (0.0, 0.5, 1.2, 14.0)


def fold(x, side):
    """The place of a point that is reflected at 0 and at the side."""
    x %= 2 * side
    return 2 * side - x if x > side else x


def start(seed=4):
    rnd, out = random.Random(seed), []
    while len(out) < N:
        p = (rnd.uniform(0.05, L / 2 - 0.07), rnd.uniform(0.05, H - 0.05))
        if all(math.dist(p, q[:2]) > 0.11 for q in out):
            a, v = rnd.uniform(0, 2 * math.pi), rnd.gauss(1.0, 0.25)
            out.append((*p, v * math.cos(a), v * math.sin(a)))
    return out


@figure("p2-04-gas-expands", size=(FULL, 1.75), kind="particles",
        alt="Four pictures of a box with 40 particles. First a wall in the middle holds all 40 on the left. After the wall "
            "is gone the numbers on the left and on the right become 34 and 6, then 24 and 16, then 22 and 18.")
def gas_expands(c):
    crowd, seen = start(), []
    for k, t in enumerate(TIMES):
        x0 = k * 2.3
        c.path([(x0, 0), (x0 + L, 0), (x0 + L, H), (x0, H)], closed=True, width=0.9, layer=BACK)
        c.segment((x0 + L / 2, 0), (x0 + L / 2, H), color="ink" if k == 0 else "muted", width=1.4 if k == 0 else 0.5,
                  dash="solid" if k == 0 else "dashed")
        left = 0
        for x, y, u, v in crowd:
            p = (fold(x + u * t, L), fold(y + v * t, H))
            left += p[0] < L / 2
            c.circle((x0 + min(max(p[0], 0.05), L - 0.05), min(max(p[1], 0.05), H - 0.05)), 0.042, color="accent", fill="accent")
        seen.append(left)
        c.text((x0 + L / 4, -0.2), str(left), pos="center")
        c.text((x0 + 3 * L / 4, -0.2), str(N - left), pos="center")
        c.text((x0 + L / 2, H + 0.2), ("the wall holds", "the wall is gone", "a little later", "much later")[k],
               pos="center", color="muted")
    assert seen == [40, 34, 24, 22], seen
