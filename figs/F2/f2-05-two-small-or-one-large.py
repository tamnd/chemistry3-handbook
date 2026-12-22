"""F2, Chapter 5, fig:mak-two-small. The same 20 mL of water in one, two and four rinses: what is left, on a scale of tens."""

import math

from _f2_05 import DEEP, PALE, WATER, tint

from chb.figlib import WIDE, figure

REST, WATER_ML = 0.5, 20.0
LEFT = {n: (REST / (REST + WATER_ML / n)) ** n for n in (1, 2, 4)}          # the share of the 1 percent
assert [round(LEFT[1], 3), round(LEFT[2], 4)] == [0.024, 0.0023] and round(LEFT[4], 5) == 0.00007 and 10 < LEFT[1] / LEFT[2] < 11


@figure("f2-05-two-small-or-one-large", size=(WIDE, 2.3), kind="graph",
        alt="Three bars on a scale where each step is a factor of ten. One rinse with 20 millilitres leaves 0.024 percent of the salt, two rinses with 10 leave 0.0023 percent, "
            "and four rinses with 5 leave 0.00007 percent.")
def two_small(c):
    x0, k = 3.4, 1.55                                         # the axis starts at 0.00001 percent

    def X(share):
        return x0 + k * (math.log10(share) + 5)

    for i, name in enumerate(("0.00001", "0.0001", "0.001", "0.01", "0.1")):
        c.segment((x0 + k * i, -0.35), (x0 + k * i, 4.3 if i < 4 else -0.2), color="light" if i < 4 else "ink", width=0.4)
        c.text((x0 + k * i, -0.4), name, pos="below", size="footnotesize", tick=True)
    c.segment((x0, -0.35), (x0 + 4.2 * k, -0.35), width=0.5)
    c.text((x0 + 2 * k, -0.95), "salt left in the beaker, \\% of all", pos="below")
    for i, (n, share) in enumerate(LEFT.items()):
        y = 3.5 - 1.45 * i
        for j in range(n):                                      # the glasses of water, each as high as its share
            h = 0.95 / n
            x = -1.6 + 0.62 * j
            c.path([(x, y - 0.1), (x + 0.48, y - 0.1), (x + 0.48, y - 0.1 + h), (x, y - 0.1 + h)], closed=True, color=WATER, fill=PALE if n == 1 else tint(WATER, 0.8), width=0.5)
            c.path([(x, y + 0.95), (x, y - 0.1), (x + 0.48, y - 0.1), (x + 0.48, y + 0.95)], width=0.8)
        c.text((2.9, y + 0.35), f"{n} × {WATER_ML / n:g} mL", pos="left") if n < 3 else c.text((2.9, y + 0.35), "4 × 5 mL", pos="left")
        c.path([(x0, y), (X(share), y), (X(share), y + 0.75), (x0, y + 0.75)], closed=True, fill=DEEP, color=WATER, width=0.8)
        c.text((X(share) + 0.1, y + 0.37), f"{share:.3f}" if n == 1 else f"{share:.4f}" if n == 2 else f"{share:.5f}", pos="right")
