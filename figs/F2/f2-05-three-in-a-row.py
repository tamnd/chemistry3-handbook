"""F2, Chapter 5, fig:mak-three-in-a-row. A stock and three flasks, each ten times weaker, with a box of the same size from each."""

import random

from _f2_05 import SALT, WATER, flask, tint

from chb.figlib import FULL, figure

STOCK, FACTOR, DOTS = 0.150, 10, 100
ROW = [STOCK / FACTOR ** i for i in range(4)]
assert [f"{c:.6g}" for c in ROW] == ["0.15", "0.015", "0.0015", "0.00015"]
NAMES = ("0.150", "0.0150", "0.00150", "0.000150")
FILL = (0.45, 0.68, 0.80, 0.90)


@figure("f2-05-three-in-a-row", size=(FULL, 3.0), kind="apparatus",
        alt="Four volumetric flasks in a row, the stock and three weaker solutions, joined by arrows that say 10 millilitres to 100 millilitres. Under each flask a box of the same size: "
            "with 100 dots, with 10 dots, with one dot and with none.")
def three(c):
    c.view(-4.0, 37.0, -8.6, 15.2)
    rng = random.Random(4)
    for i, (name, pale) in enumerate(zip(NAMES, FILL, strict=True)):
        x = 11.0 * i
        flask(c, (x, 0), 100, fill=tint(WATER, pale))
        c.text((x, -0.35), f"{name} mol/L", pos="below")
        if i < 3:
            c.path([(x + 1.2, 12.2), (x + 3.4, 13.4), (x + 7.6, 13.4), (x + 9.8, 12.2)], color=WATER, width=1.2, arrow="->", smooth=True)
            c.text((x + 5.5, 13.7), "10 mL", pos="above", gap=0, size="footnotesize", color=WATER)
        box = (x - 2.4, -7.4, x + 2.4, -2.6)
        c.path([(box[0], box[1]), (box[2], box[1]), (box[2], box[3]), (box[0], box[3])], closed=True, fill="white", color="muted", width=0.9)
        n, spots = round(DOTS / FACTOR ** i), []
        while len(spots) < n:
            p = (rng.uniform(box[0] + 0.25, box[2] - 0.25), rng.uniform(box[1] + 0.25, box[3] - 0.25))
            if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > 0.36 ** 2 for q in spots):
                spots.append(p)
        for p in spots:
            c.circle(p, 0.13, fill=SALT, color=None)
        c.text((x, -7.55), ("100", "10", "1", "1 in ten boxes")[i], pos="below", size="footnotesize")
