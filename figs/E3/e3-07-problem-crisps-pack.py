"""E3, Chapter 7, fig:oil-problem-crisps. A bag of crisps with its gas and its fat in numbers."""

import math

from _e3_07 import FAT, FAT_LIGHT, FULL, GREY, figure, math, page, tint, words


@figure("e3-07-problem-crisps-pack", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="A closed bag. In its lower part lie yellow crisps, and above them is gas. Beside it stand the numbers 900 mL of gas "
            "and 100 g of crisps with 33 g of fat.")
def crisps(c):
    page(c, FULL, 2.5)
    x0, x1, y0, y1 = 3.1, 6.7, 0.5, 5.9
    n = 18
    teeth = [(x0 + (x1 - x0) * k / n, y1 + (0.12 if k % 2 else 0)) for k in range(n + 1)]
    bottom = [(x1 - (x1 - x0) * k / n, y0 - (0.12 if k % 2 else 0)) for k in range(n + 1)]
    c.polygon([*teeth, (x1 + 0.15, 3.2), *bottom, (x0 - 0.15, 3.2)], fill=tint(GREY, 0.93), color=GREY, width=1.4)
    for px, py, a in ((3.75, 1.0, 12), (4.75, 0.95, -10), (5.8, 1.05, 8), (4.2, 1.5, -14), (5.25, 1.5, 16), (6.1, 1.65, -8), (3.75, 1.95, 10), (4.8, 2.05, -6), (5.6, 2.2, 14)):
        t0 = math.radians(a)
        pts = []
        for t in range(0, 361, 15):
            u, v = 0.5 * math.cos(math.radians(t)), 0.2 * math.sin(math.radians(t)) + 0.1 * math.cos(math.radians(2 * t))
            pts.append((px + u * math.cos(t0) - v * math.sin(t0), py + u * math.sin(t0) + v * math.cos(t0)))
        c.polygon(pts, fill=FAT_LIGHT, color=FAT, width=1.0)
    c.arrow((7.6, 4.3), (5.3, 4.3), color=GREY)
    words(c, 7.8, 4.3, "900 mL of gas", pos="right")
    c.arrow((7.6, 1.7), (6.5, 1.7), color=GREY)
    words(c, 7.8, 1.9, "100 g of crisps", pos="right")
    words(c, 7.8, 1.45, "with 33 g of fat", pos="right", color=FAT)
