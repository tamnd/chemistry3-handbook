"""P3, Chapter 9, fig:ice-bubble. The inside of a small bubble in warm water and of a large one in boiling water, as molecules."""

import math

from _p3_09 import HEAT, OXYGEN, POOL, STEAM, WATER, WORK, page, rect, water, words

from chb.figlib import FULL, figure

NITROGEN = "#2563EB"


def pair(c, x, y, r, turn, fill=NITROGEN):
    dx, dy = 0.62 * r * math.cos(turn), 0.62 * r * math.sin(turn)
    for s in (-1, 1):
        c.circle((x + s * dx, y + s * dy), r, n=30, fill=fill, color="ink", width=0.6)


def crowd(c, x0, x1, holes):
    k = 0
    for j in range(15):
        for i in range(17):
            x, y = x0 + 0.24 + 0.375 * (i + 0.5 * (j % 2)), 0.95 + 0.37 * j
            if x > x1 - 0.2 or y > 6.1 or any(math.dist((x, y), h[:2]) < h[2] + 0.17 for h in holes):
                continue
            k += 1
            water(c, x, y, 0.105, 137.0 * k)


@figure("p3-09-misconception-bubbles-are-air", size=(FULL, 3.1), aspect="auto", kind="particles",
        alt="Left: a small bubble in warm water, with four pairs of blue balls and one pair of red balls, the nitrogen and the oxygen of the air, and one water molecule. Right: a large bubble in boiling water, with only water molecules, far apart. The molecules of the liquid around both are the same, close together.")
def bubbles(c):
    page(c, FULL, 3.1)
    for x0, x1, hole, title, col in ((0.1, 6.45, (3.25, 3.35, 0.95), "warm water, 50 °C", WATER), (7.0, 13.35, (10.2, 3.5, 2.1), "boiling water, 100 °C", HEAT)):
        rect(c, x0, 0.7, x1, 6.25, POOL, None)
        crowd(c, x0, x1, [hole])
        c.circle(hole[:2], hole[2], n=90, fill="white", color=WATER, width=1.4)
        words(c, (x0 + x1) / 2, 6.75, title, col)
    for k, (x, y, t) in enumerate(((2.75, 3.75, 0.4), (3.5, 3.9, 1.9), (2.8, 3.0, 2.6), (3.75, 3.25, 0.9), (3.3, 2.75, 0.2))):
        pair(c, x, y, 0.12, t, OXYGEN if k == 3 else NITROGEN)          # one in five is oxygen
    water(c, 3.25, 3.4, 0.12, 40.0)
    for k, (x, y) in enumerate(((9.1, 4.4), (10.3, 4.9), (11.4, 4.2), (8.9, 3.1), (10.1, 3.6), (11.5, 2.9), (9.7, 2.2), (10.8, 2.0))):
        water(c, x, y, 0.13, 100.0 * k)
    words(c, 3.25, 0.3, "in the bubble: air and a little water", WORK, size="small")
    words(c, 10.2, 0.3, "in the bubble: water, as a gas", STEAM, size="small")
