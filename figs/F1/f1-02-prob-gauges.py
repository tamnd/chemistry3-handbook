"""F1, Chapter 2, fig:lgs-prob-gauges. Three equal volumes of rain with pH 4, 5 and 6 go into one bottle."""

import random

from _f1_02 import BLUE, RED

from chb.figlib import FULL, figure, tint

PH = (4, 5, 6)
CROWD = [10 ** (6 - p) for p in PH]
assert CROWD == [100, 10, 1]


@figure("f1-02-prob-gauges", size=(FULL, 2.3), kind="drawing",
        alt="Three rain gauges with the same volume of water. The first, pH 4, has 100 dots for its hydrogen ions, the second, pH 5, has 10, and the "
            "third, pH 6, has one. Arrows lead from the three into one bottle with the label pH 5.00 and a question mark.")
def prob_gauges(c):
    for i, (p, n) in enumerate(zip(PH, CROWD, strict=True)):
        x = 0.4 + 3.9 * i
        c.polygon([(x, 1.6), (x + 2.6, 1.6), (x + 2.6, 5.9), (x, 5.9)], fill=tint(BLUE, 0.85), color="none", width=0)
        c.path([(x, 7.2), (x, 1.6), (x + 2.6, 1.6), (x + 2.6, 7.2)], width=1.2)
        spots = random.Random(2 + i).sample(range(100), n)
        for j in range(n):
            u, v = spots[j] % 10 + 0.5, spots[j] // 10 + 0.5
            c.circle((x + 0.26 * u, 1.6 + 0.43 * v), 0.075, n=16, color=RED, fill=RED, width=0.4)
        c.label((x + 1.3, 0.6), rf"\mathrm{{pH}}\ {p}.00", pos="center")
    c.arrow((11.4, 4.2), (13.4, 4.2), width=1.3)
    c.polygon([(14.6, 0.4), (19.4, 0.4), (19.4, 5.6), (14.6, 5.6)], fill=tint(BLUE, 0.85), color="none", width=0)
    c.path([(16.2, 8.6), (16.2, 7.6), (14.6, 6.4), (14.6, 0.4), (19.4, 0.4), (19.4, 6.4), (17.8, 7.6), (17.8, 8.6)], width=1.2)
    c.rounded_rect(15.2, 2.0, 18.8, 4.2, 0.15, width=0.9, fill="white")
    c.label((17.0, 3.1), r"\mathrm{pH}\ 5.00\,?", pos="center")
