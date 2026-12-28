"""P8, Chapter 10, fig:stl-atmosphere. One rule for the air over a mountain and for grains in water."""

import math
import random

from _p8_10 import BACK, GRAIN, RED, STRUT, WATER, grains, length, page, says, tint, words

from chb.figlib import figure

H = 5.4
HALF = length(0.25e-6) * math.log(2) / 1e-4
assert round(HALF, 3) == 0.215


@figure("p8-10-atmosphere-in-a-drop", size=(5.3, 3.2), kind="drawing",
     alt="Left dots of air stand over a mountain, dense below and thin above, and a mark says that half is left at 5.9 km. Right grains stand in a layer of water of 0.1 mm in the same way. Most of them are low, and a few are near the top.")
def atmosphere_in_a_drop(c):
    page(c, 5.3, 3.2)
    rng = random.Random(17)
    for x0, x1, half, col, n, r in ((1.6, 6.0, 5.9 / 12, "#64748B", 330, 0.035), (8.0, 12.4, HALF, GRAIN, 150, 0.07)):
        lg = half / math.log(2) * H
        c.polygon([(x0, 0.9), (x1, 0.9), (x1, 0.9 + H), (x0, 0.9 + H)], fill=tint(WATER, 0.94 if n == 330 else 0.84), color="muted", width=0.7, layer=BACK)
        put = []
        while len(put) < n:
            z = -lg * math.log(1 - rng.random() * (1 - math.exp(-H / lg)))
            x = rng.uniform(x0 + 0.1, x1 - 0.1)
            y = 0.9 + z
            if y > 0.9 + H - 0.1 or y < 0.9 + r:
                continue
            if n == 330 and y < 0.95 + max(0, 2.1 - 1.25 * abs(x - 3.7)):
                continue
            if any(math.hypot(x - a, y - b) < 2 * r for a, b in put):
                continue
            put.append((x, y))
        grains(c, put, r, col)
        y = 0.9 + half * H
        c.segment((x0, y), (x1, y), color=RED, width=1.0, dash="dashed")
        words(c, x1 + 0.12, y, ["half", "is left"], pos="right", colour=RED, size="small")
    c.polygon([(2.02, 0.9), (3.7, 3.0), (5.38, 0.9)], fill=tint("#8B5E34", 0.5), color="#8B5E34", width=1.0)
    words(c, 3.8, 6.75, "air")
    words(c, 10.2, 6.75, "grains of quartz, 0.25 µm")
    for x, a, b in ((1.6, "0", "12 km"), (8.0, "0", "0.1 mm")):
        c.text((x - 0.12, 0.95), STRUT + a, pos="left", gap=0)
        c.text((x - 0.12, 6.25), STRUT + b, pos="left", gap=0)
    c.text((1.48, 0.9 + 5.9 / 12 * H), STRUT + "5.9 km", pos="left", color=RED, gap=0)
    c.text((7.88, 0.9 + HALF * H), STRUT + "0.02 mm", pos="left", color=RED, gap=0)
    says(c, 13.2, 0.4, "simulated places by the height law")
