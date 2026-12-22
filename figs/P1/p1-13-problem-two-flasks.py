"""P1, Chapter 13, fig:gas-problem-two-flasks. Two flasks with a closed tap between them."""

import math

from _p1_13 import AIR, OXYGEN

from chb.figlib import BACK, FULL, figure, tint

LEFT, RIGHT = (2.0, 300), (1.0, 600)                    # L, kPa
assert (LEFT[0] * LEFT[1] + RIGHT[0] * RIGHT[1]) / (LEFT[0] + RIGHT[0]) == 400


@figure("p1-13-problem-two-flasks", size=(0.8 * FULL, 1.7), kind="drawing",
        alt="Two round flasks joined by a tube with a closed tap. The left one has 2.0 L and nitrogen at 300 kPa. The right "
            "one has 1.0 L and oxygen at 600 kPa.")
def two_flasks(c):
    r1, r2 = 3.0, 3.0 * (RIGHT[0] / LEFT[0]) ** (1 / 3)
    a, b = (0, 0), (r1 + 3.6 + r2, 0)
    h = 0.3
    for (x, y), r, col, sign in ((a, r1, AIR, 1), (b, r2, OXYGEN, -1)):
        t = math.asin(h / r)
        pts = [(x + sign * r * math.cos(t + i * (2 * math.pi - 2 * t) / 80), y + r * math.sin(t + i * (2 * math.pi - 2 * t) / 80))
               for i in range(81)]
        c.path(pts, color=None, fill=tint(col, 0.85), closed=True, layer=BACK)
        c.path(pts, width=1.3)
    for s in (h, -h):
        c.segment((r1 * math.cos(math.asin(h / r1)), s), (b[0] - r2 * math.cos(math.asin(h / r2)), s), width=1.1)
    m = r1 + 1.8
    c.segment((m, -0.75), (m, 1.3), width=2.4)
    c.segment((m - 0.6, 1.3), (m + 0.6, 1.3), width=2.4)
    c.text((m, -1.5), "tap", pos="center")
    for (x, _), gas, (vol, p), col in ((a, "nitrogen", LEFT, AIR), (b, "oxygen", RIGHT, OXYGEN)):
        c.text((x, 0.95), gas, color=col, pos="center")
        c.text((x, 0.0), f"{vol:.1f} L", pos="center")
        c.text((x, -0.95), f"{p} kPa", pos="center")
