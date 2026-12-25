"""P7, Chapter 13, fig:pwr-skin-on-graphite. The skin between graphite and liquid."""

import random

from _p7_13 import BACK, CARBON, LITHIUM, MARK, STRUT, WATER, bead, box, ion, page, tint

from chb.figlib import FULL, figure

SALT, LARGE = "#D6A21A", "#8A7F72"


@figure("p7-13-skin-on-graphite", size=(FULL, 2.7), kind="particles",
        alt="From left to right: a stack of carbon sheets with lithium between them, a layer of small angular grains of salt, a layer of longer curled molecules, and pale liquid with positive lithium ions. One ion passes through the skin toward the graphite. "
            "Some balls of lithium stick in the skin. An electron in the graphite has an arrow that ends at the skin.")
def skin(c):
    page(c, FULL, 2.7)
    y0, y1 = 1.1, 5.6
    rnd = random.Random(5)
    box(c, 8.6, y0, 13.1, y1, colour=None, fill=tint(WATER, 0.87), layer=BACK)
    for k in range(7):
        y = y0 + 0.25 + 0.66 * k
        c.segment((0.3, y), (4.0, y), color=CARBON, width=2.2)
        if k < 6 and k != 2:
            for i in range(3):
                bead(c, 0.8 + 1.0 * i + 0.4 * (k % 2), y + 0.33, 0.17)
    n = 0
    for i in range(4):
        for j in range(9):
            x, y = 4.4 + 0.47 * i + 0.05 * rnd.random(), y0 + 0.25 + 0.5 * j + (0.1 if i % 2 else 0)
            if y > y1 - 0.1 or j == 5:
                continue
            n += 1
            if n % 8 == 3:
                bead(c, x, y, 0.16)
                continue
            c.path([(x - 0.18, y - 0.16), (x + 0.19, y - 0.2), (x + 0.2, y + 0.17), (x - 0.17, y + 0.2)], closed=True, color=SALT, width=0.7, fill=tint(SALT, 0.55), layer=MARK)
    for i in range(3):
        for j in range(8):
            x, y = 6.45 + 0.75 * i, y0 + 0.3 + 0.56 * j + (0.12 if i % 2 else 0)
            if abs(y - 3.75) < 0.32 or y > y1 - 0.1:
                continue
            if (i, j) in ((1, 1), (2, 6)):
                bead(c, x, y, 0.16)
                continue
            pts = [(x - 0.28 + 0.14 * k, y + 0.1 * (1 if k % 2 else -1)) for k in range(5)]
            c.path(pts, color=LARGE, width=2.4, layer=MARK)
    for x, y in ((9.3, 1.75), (11.0, 2.6), (12.3, 1.7), (12.2, 4.7), (10.2, 4.9)):
        ion(c, x, y, 1, 0.19, name="")
    ion(c, 9.5, 3.72, 1, 0.19, name="")
    c.arrow((9.2, 3.72), (4.1, 3.72), color=LITHIUM, width=1.8, layer=MARK)
    c.text((11.2, 3.72), STRUT + "ions pass")
    c.arrow((1.9, 2.85), (3.62, 2.85), color="accent", width=1.8, layer=MARK)
    c.circle((1.7, 2.85), 0.16, color="accent", fill="accent", layer=MARK)
    c.segment((1.62, 2.85), (1.78, 2.85), color="white", width=1.2, layer=MARK)
    c.segment((3.72, 2.6), (3.72, 3.1), color="accent", width=2.2, layer=MARK)
    for x, words in ((2.15, "graphite"), (5.1, "salts"), (7.2, "larger molecules"), (10.9, "liquid")):
        c.text((x, 5.95), STRUT + words)
    c.brace((8.45, 0.95), (4.15, 0.95), r"\textup{skin}")
