"""P8, Chapter 10, fig:stl-three-views. See, grains, symbols."""

import math
import random

from _p8_10 import BACK, GOLD, MARK, RED, T, WATER, grain, grains, page, tint, words

from chb.figlib import figure

LG = 1.7


@figure("p8-10-three-views-colloid", size=(5.3, 2.9), kind="three-views",
     alt="Three pictures in a row. A glass whose red colour gets paler from the bottom to the top. A window with grains that are dense below and rare above, one of them with a tangled path. A sheet with the height law, the gravitational length and the word that the energy of a grain is its pull times its height.")
def three_views_colloid(c):
    page(c, 5.3, 2.9)
    for x, n in ((2.2, "see"), (6.75, "grains"), (11.0, "symbols")):
        words(c, x, 6.75, n)
    RUBY = "#B4233C"
    for k in range(24):
        y = 1.0 + 4.6 * k / 24
        c.polygon([(1.0, y), (3.4, y), (3.4, y + 4.7 / 24), (1.0, y + 4.7 / 24)], fill=tint(RUBY, 1 - 0.75 * math.exp(-(y - 1.0) / LG)), color=None, width=0, layer=BACK)
    c.path([(1.0, 6.1), (1.0, 1.0), (3.4, 1.0), (3.4, 6.1)], color="ink", width=1.6)
    rng = random.Random(33)
    c.polygon([(5.1, 1.0), (8.4, 1.0), (8.4, 5.7), (5.1, 5.7)], fill=tint(WATER, 0.88), color="ink", width=1.0, layer=BACK)
    put = []
    while len(put) < 75:
        q = (rng.uniform(5.25, 8.25), 1.1 + rng.expovariate(1 / LG))
        if q[1] < 5.55 and all(math.hypot(q[0] - a, q[1] - b) > 0.2 for a, b in put):
            put.append(q)
    grains(c, put, 0.09, GOLD)
    x, y = 6.2, 1.9
    walk = [(x, y)]
    for _ in range(70):
        x, y = min(8.2, max(5.3, x + rng.gauss(0.02, 0.16))), min(5.5, max(1.2, y + rng.gauss(0.035, 0.16)))
        walk.append((x, y))
    c.path(walk, color=RED, width=0.9, layer=MARK)
    grain(c, x, y, 0.12, RED)
    c.segment((3.4, 3.2), (5.1, 5.7), color="muted", width=0.7, dash="dashed")
    c.segment((3.4, 3.0), (5.1, 1.0), color="muted", width=0.7, dash="dashed")
    for y, t in ((5.0, "$n(z) = n(0)\\,\\mathrm{e}^{-z/l_\\mathrm{g}}$"), (3.5, "$l_\\mathrm{g} = \\frac{k_\\mathrm{B}T}{F}$"), (2.0, "$\\varepsilon = Fz$")):
        c.text((11.0, y), t, pos="center", gap=0)
