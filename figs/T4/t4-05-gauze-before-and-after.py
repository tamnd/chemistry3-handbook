"""T4, Chapter 5: wires of a net before and after"""

import math
import random

from _t4_05 import figure, FULL, GREY, page, panel, PLATINUM, says, tint, words

H = 2.65


def crust(c, x0, y0, x1, y1, seed):
    """Round lumps on both sides of a wire. Their places come from a fixed seed."""
    rnd = random.Random(seed)
    n = round(math.hypot(x1 - x0, y1 - y0) / 0.17)
    for k in range(n):
        t = (k + 0.5) / n
        for side in (-1, 1):
            d, r = side * (0.24 + 0.1 * rnd.random()), 0.11 + 0.06 * rnd.random()
            x, y = (x0 + t * (x1 - x0), y0 + d) if y0 == y1 else (x0 + d, y0 + t * (y1 - y0))
            c.circle((x, y), r, color=GREY, width=0.6, fill=tint(PLATINUM, 0.62))


@figure("t4-05-gauze-before-and-after", size=(FULL, H), kind="drawing",
        alt="Two pictures of a woven net from near. On the left the wires are smooth. On the right, after 2000 hours, the same wires are covered with round crusts that look like cauliflower.")
def f(c):
    page(c, FULL, H)
    for x0, title in ((0.1, "new"), (6.85, "after 2000 hours")):
        panel(c, x0, 0.9, x0 + 6.45, 6.0)
        words(c, x0 + 3.22, 6.35, title)
    for x0, old in ((0.1, False), (6.85, True)):
        for i in range(3):
            y = 1.75 + 1.7 * i
            for a, b in ((x0 + 0.1, x0 + 6.35),):
                if old:
                    crust(c, a, y, b, y, 7 + i)
                c.polygon([(a, y - 0.26), (b, y - 0.26), (b, y + 0.26), (a, y + 0.26)], color=None if old else GREY, width=0.8, fill=tint(PLATINUM, 0.45))
        for i in range(3):
            x = x0 + 1.15 + 2.07 * i
            if old:
                crust(c, x, 1.0, x, 5.9, 20 + i)
            c.polygon([(x - 0.26, 1.0), (x + 0.26, 1.0), (x + 0.26, 5.9), (x - 0.26, 5.9)], color=None if old else GREY, width=0.8, fill=tint(PLATINUM, 0.6))
    words(c, 0.2, 0.45, "smooth wires", pos="right")
    words(c, 6.95, 0.45, "crusts", pos="right")
    says(c, 13.3, 0.45, "drawn from a description")
