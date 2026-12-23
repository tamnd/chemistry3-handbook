"""S14, Chapter 1, fig:tie-most-are-between. Three towns, and houses along the roads between them."""

import math
import random

from _s14_01 import MARK, page, tint

from chb.figlib import WIDE, figure

ROAD = "#9CA3AF"


def house(c, x, y, colour="#9CA3AF", s=0.13):
    c.path([(x - s, y - s), (x + s, y - s), (x + s, y + 0.5 * s), (x, y + 1.6 * s), (x - s, y + 0.5 * s)], closed=True, color=colour, width=0.7, fill=tint(colour, 0.5))


@figure("s14-01-most-are-between", size=(WIDE, 2.55), kind="map",
        alt="A map with three towns, named give, share and pool, and a road between each two. Small houses stand along the three roads and in the "
            "middle. NaCl has its house close to give, H2 in the town share, Cu close to pool, and HCl on the road between share and give.")
def between(c):
    page(c, WIDE, 2.55)
    town = {"give": (1.9, 1.15), "share": (8.9, 1.15), "pool": (5.4, 5.35)}
    names = list(town)
    for a, b in ((0, 1), (1, 2), (2, 0)):
        c.path([town[names[a]], town[names[b]]], color=tint(ROAD, 0.45), width=6)
    rnd = random.Random(8)
    for a, b in ((0, 1), (1, 2), (2, 0)):
        (x0, y0), (x1, y1) = town[names[a]], town[names[b]]
        n = math.hypot(x1 - x0, y1 - y0)
        for i in range(8):
            t, s = 0.27 + 0.46 * i / 7, (1 if i % 2 else -1) * (0.3 + 0.12 * rnd.random())
            p = (x0 + t * (x1 - x0) - s * (y1 - y0) / n, y0 + t * (y1 - y0) + s * (x1 - x0) / n)
            if not (a == 0 and i in (3, 4, 5)) and not (a == 1 and i == 0):
                house(c, *p)
    for p in ((4.7, 2.5), (5.9, 2.7), (5.3, 3.2)):
        house(c, *p)
    for name, (x, y) in town.items():
        c.circle((x, y), 0.55, color=MARK, width=1.2, fill=tint(MARK, 0.8))
        c.text((x, y), rf"\textbf{{{name}}}", pos="center", color=MARK)
    for formula, p, to, pos in ((r"\mathrm{NaCl}", (2.15, 2.05), (2.15, 2.15), "above"), (r"\mathrm{H_2}", (8.65, 2.05), (8.65, 2.15), "above"),
                                (r"\mathrm{Cu}", (6.35, 5.35), (6.5, 5.35), "right"), (r"\mathrm{HCl}", (6.1, 0.75), (6.1, 0.65), "below")):
        house(c, *p, colour="#B45309", s=0.16)
        c.label(to, formula, pos=pos, gap=5)
