"""S15, Chapter 2, fig:doz-where-is-the-stack. Four choices for the height of a stack of paper."""

import math

from _s15 import MARK, page
from _s15_02 import words

from chb.figlib import figure, tint

SIZE = (5.0, 2.3)
W = 2.54 * SIZE[0] / 4


def cloud(c, x, y, s):
    for dx, dy, r in ((-0.42, 0, 0.26), (0, 0.12, 0.36), (0.42, 0, 0.26)):
        c.circle((x + s * dx, y + s * dy), s * r, color=None, fill=tint("ink", 0.82))


@figure("s15-02-where-is-the-stack", size=SIZE, kind="drawing",
        alt="Four pictures side by side, each with a stack of paper that starts on the ground. In the first it ends at the ceiling of a room, in the second at a cloud, "
            "in the third at the Moon. In the fourth it goes past the Moon and out of the picture.")
def stack(c):
    page(c, *SIZE)
    for k, lines in enumerate((["to the ceiling"], ["to the clouds"], ["to the Moon"], ["further than", "the Moon"])):
        x = k * W + W / 2
        c.rounded_rect(k * W + 0.08, 1.15, (k + 1) * W - 0.08, 5.75, 0.08, color="muted", width=0.6, fill="white")
        c.segment((k * W + 0.08, 1.55), ((k + 1) * W - 0.08, 1.55), width=1.2)
        top = (3.3, 4.3, 4.45, 5.75)[k]
        w = 0.5
        if k == 0:
            c.path([(x - 1.2, 1.55), (x - 1.2, 3.3), (x + 1.2, 3.3), (x + 1.2, 1.55)], width=1.2)
            c.path([(x - 1.4, 3.3), (x, 4.5), (x + 1.4, 3.3)], closed=True, width=1.0, fill=tint("#B45309", 0.8))
            c.rounded_rect(x + 0.5, 2.3, x + 0.95, 2.8, 0.02, width=0.6, fill=tint("#0369A1", 0.8))
        if k == 1:
            cloud(c, x - 0.85, 4.3, 0.95)
            cloud(c, x + 0.8, 4.75, 0.95)
        if k >= 2:
            y = 4.85 if k == 2 else 3.6
            u = x if k == 2 else x + 0.8
            c.circle((u, y), 0.42, width=0.8, fill=tint("ink", 0.88))
            for a, r in ((40, 0.2), (170, 0.22), (290, 0.18)):
                c.circle((u + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))), 0.07, width=0.4, fill=tint("ink", 0.75))
        n = round((top - 1.6) / 0.13)
        for j in range(n):
            v = 1.55 + (top - 1.55) * j / n
            c.path([(x - w / 2, v), (x + w / 2, v), (x + w / 2, v + (top - 1.55) / n), (x - w / 2, v + (top - 1.55) / n)], closed=True, width=0.35,
                   color=MARK, fill="white")
        words(c, x, 0.72 if len(lines) == 1 else 0.78, lines, pos="center")
