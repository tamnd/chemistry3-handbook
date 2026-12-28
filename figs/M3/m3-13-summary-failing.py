"""M3, Chapter 13. Four families of failing that need time, in five small pictures with their clocks."""

import math

from _m3 import BACK, CERAMIC, CRACK, LINE, METAL, POLYMER, PULL, page, rect, says, tint, words
from _m3_13 import chain, clock, counter

from chb.figlib import FULL, figure


@figure("m3-13-summary-failing", size=(FULL, 3.2), kind="drawing",
        alt="Five small pictures in a row. Often: a bar that swings up and down, and a counter. Long: a bar that sags under a "
            "weight, and a clock. Hot: a scale with a red upper part. Eaten: a bar with pits under drops of water. Changed: three "
            "chains that are cut in the sun. Below each stands what its clock counts: loads, hours, degrees, wet days, light and "
            "air.")
def views(c):
    page(c, FULL, 3.2)
    X = [1.5 + 2.62 * i for i in range(5)]
    for x, name, col, count in zip(X, ("often", "long", "hot", "eaten", "changed"), (PULL, METAL, CRACK, CERAMIC, POLYMER), ("loads", "hours", "degrees", "wet days", "light and air")):
        c.rounded_rect(x - 1.22, 1.15, x + 1.22, 7.5, 0.15, color=col, width=0.9, fill=tint(col, 0.94), layer=BACK)
        words(c, x, 7.05, rf"\textbf{{{name}}}", colour=col)
        words(c, x, 1.65, count)
    x, y = X[0], 5.2
    rect(c, x - 1.05, y - 0.5, x - 0.8, y + 0.5, colour=LINE, fill="#9CA3AF")
    for k, col in ((0.55, "#9CA3AF"), (-0.55, "#9CA3AF"), (0, METAL)):
        c.path([(x - 0.8 + 1.5 * u, y + k * u * u) for u in (i / 20 for i in range(21))], color=col, width=3.0 if k == 0 else 1.2, dash="solid" if k == 0 else "dashed")
    c.path([(x + 0.95, y - 0.5), (x + 0.95, y + 0.5)], arrow="<->", color=PULL, width=1.6)
    counter(c, x, 3.2, "419 066")
    x = X[1]
    rect(c, x - 1.05, y - 0.35, x - 0.8, y + 0.65, colour=LINE, fill="#9CA3AF")
    c.path([(x - 0.8 + 1.5 * u, y + 0.3 - 0.55 * u * u) for u in (i / 20 for i in range(21))], color=METAL, width=3.0)
    c.segment((x + 0.6, y - 0.2), (x + 0.6, y - 0.5), color=LINE, width=1.0)
    rect(c, x + 0.3, y - 1.0, x + 0.9, y - 0.5, colour=LINE, fill="#475569")
    clock(c, x, 3.2, r=0.55)
    x = X[2]
    rect(c, x - 0.75, 3.0, x - 0.25, 6.4, colour=LINE, fill="#ffffff")
    rect(c, x - 0.75, 3.0 + 3.4 * 0.35, x - 0.25, 6.4, colour=LINE, fill=tint(CRACK, 0.45))
    words(c, x - 0.2, 6.35, "1", pos="right")
    words(c, x - 0.2, 4.19, "0.35", pos="right")
    words(c, x - 0.2, 3.05, "0", pos="right")
    x = X[3]
    pits = [(x - 1.0, 4.3), (x - 1.0, 4.9), (x - 0.6, 4.9), (x - 0.5, 4.65), (x - 0.35, 4.62), (x - 0.2, 4.9), (x + 0.15, 4.9), (x + 0.25, 4.55), (x + 0.5, 4.5), (x + 0.65, 4.9), (x + 1.0, 4.9), (x + 1.0, 4.3)]
    c.path(pits, closed=True, color=LINE, width=1.0, fill="#9CA3AF")
    for u in (-0.42, 0.4):
        c.path([(x + u, 6.2), (x + u + 0.17, 5.85), (x + u + 0.12, 5.65), (x + u, 5.58), (x + u - 0.12, 5.65), (x + u - 0.17, 5.85)], closed=True, color=PULL, width=0.8, fill=tint(PULL, 0.6))
    for u, v in ((-0.5, 3.9), (0.1, 3.75), (0.45, 3.95), (-0.15, 3.5)):
        c.circle((x + u, v), 0.09, fill=CERAMIC, color=CERAMIC, width=0.4)
    x = X[4]
    c.circle((x, 6.05), 0.27, fill="#FBBF24", color=CERAMIC, width=1.0)
    for k in range(8):
        a = math.pi * k / 4 + 0.2
        c.segment((x + 0.36 * math.cos(a), 6.05 + 0.36 * math.sin(a)), (x + 0.5 * math.cos(a), 6.05 + 0.5 * math.sin(a)), color=CERAMIC, width=1.0)
    for i, cuts in enumerate(((0.2, 0.62), (0.4, 0.8), (0.3, 0.55))):
        chain(c, x - 1.0, 5.0 - 0.75 * i, 2.0, amp=0.15, waves=3, phase=i, cut=cuts)
    says(c, 13.2, 0.55, "drawn")
    words(c, 0.3, 0.55, "below: what the clock of each one counts", pos="right", gap=0, colour="mutedtext")
