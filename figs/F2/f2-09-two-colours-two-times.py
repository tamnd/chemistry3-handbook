"""F2, Chapter 9, fig:tlc-two-colours. At one moment: 11 of 16 blue molecules in the water, and 4 of 16 yellow ones."""

import random

from _f2_09 import BLUE, EDGE, WATER, YELLOW, page, tint

from chb.figlib import WIDE, figure

IN_WATER = {"blue": 11, "yellow": 4}
N = 16
assert round(IN_WATER["blue"] / N, 2) == 0.69 and IN_WATER["yellow"] / N == 0.25


@figure("f2-09-two-colours-two-times", size=(WIDE, 2.4), kind="particles",
        alt="Two boxes with a fibre in the middle and water on both sides. In the first, 11 of 16 blue molecules are in the water and 5 are on the fibre. In the second, 4 of 16 yellow molecules are in the water and 12 are on the fibre.")
def two_colours(c):
    page(c, WIDE, 2.4)
    r = random.Random(6)
    w, h, base = 4.7, 4.3, 1.45
    for i, (name, colour, mark) in enumerate((("blue", BLUE, "B"), ("yellow", YELLOW, "Y"))):
        x = 0.35 + 5.4 * i
        c.path([(x, base), (x + w, base), (x + w, base + h), (x, base + h)], closed=True, fill=tint(WATER, 0.86), color="muted", width=0.7)
        a, b = x + w / 2 - 0.35, x + w / 2 + 0.35
        c.path([(a, base), (b, base), (b, base + h), (a, base + h)], closed=True, fill="#EFE3C4", color=EDGE, width=0.8)
        free, on = IN_WATER[name], N - IN_WATER[name]
        places = []
        for j in range(on):
            side = -1 if j % 2 else 1
            m = (on + 1) // 2 if side > 0 else on // 2
            places.append((x + w / 2 + side * (0.35 + 0.2), base + h * (j // 2 + 0.5) / m + r.uniform(-0.05, 0.05)))
        while len(places) < N:
            q = (r.uniform(x + 0.25, x + w - 0.25), r.uniform(base + 0.25, base + h - 0.25))
            if abs(q[0] - x - w / 2) > 0.95 and all((q[0] - u) ** 2 + (q[1] - v) ** 2 > 0.6 ** 2 for u, v in places):
                places.append(q)
        assert len(places) == N and free == sum(abs(q[0] - x - w / 2) > 0.95 for q in places)
        for q in places:
            c.circle(q, 0.2, fill=tint(colour, 0.35), color="ink", width=0.6)
            c.text(q, mark, gap=0, size="scriptsize")
        c.text((x + w / 2, 1.0), f"{name}: {free} of {N} in the water", gap=0)
        c.text((x + w / 2, 0.5), f"share {free / N:.2f}", gap=0)
