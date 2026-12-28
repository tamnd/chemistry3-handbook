"""P8, Chapter 10, fig:stl-map. What is spread in what: nine fields."""

import math
import random

from _p8_10 import BACK, GRAIN, OIL, WATER, cross, crowd, grains, page, tint, words

from chb.figlib import figure


@figure("p8-10-map-of-in-what", size=(5.3, 2.85), kind="drawing",
     alt="A table with three rows for the state of the pieces and three columns for the state of the stuff around them. Solid pieces in a solid: coloured plastic. In a liquid: paint. In a gas: dust. Liquid pieces in a solid: jam. In a liquid: milk. In a gas: a cloud. Gas in a solid: a foam cushion. In a liquid: soap foam. Gas in gas is crossed out.")
def map_of_in_what(c):
    page(c, 5.3, 2.85)
    X = (3.0, 6.45, 9.9)
    Y = (4.35, 2.45, 0.55)
    W, H = 3.25, 1.7
    CELL = [["coloured plastic", "paint", "dust in the air"], ["jam", "milk", "a cloud"], ["foam cushion", "soap foam", ""]]
    AROUND = ((GRAIN, 0.72), (WATER, 0.8), ("#94A3B8", 0.93))
    PIECE = (GRAIN, OIL, "white")
    rng = random.Random(8)
    for j, n in enumerate(("in a solid", "in a liquid", "in a gas")):
        words(c, X[j] + W / 2, 6.45, n)
    for i, n in enumerate((["grains", "(solid)"], ["drops", "(liquid)"], ["bubbles", "(gas)"])):
        words(c, 1.55, Y[i] + H / 2, n)
        for j in range(3):
            col, k = AROUND[j]
            c.polygon([(X[j], Y[i]), (X[j] + W, Y[i]), (X[j] + W, Y[i] + H), (X[j], Y[i] + H)], fill=None if i == j == 2 else tint(col, k), color="ink", width=0.8, layer=BACK)
            if i == j == 2:
                cross(c, X[j] + W / 2, Y[i] + 1.05, 0.25)
                words(c, X[j] + W / 2, Y[i] + 0.4, "always mixes", size="small")
                continue
            for x, y in crowd(rng, 9, X[j] + 0.25, X[j] + W - 0.25, Y[i] + 0.78, Y[i] + H - 0.22, apart=0.36):
                if i == 0:
                    c.polygon([(x + 0.13 * math.cos(a), y + 0.13 * math.sin(a)) for a in (0.3, 1.5, 2.9, 4.1, 5.4)], fill=tint(GRAIN, 0.2), color=GRAIN, width=0.7)
                else:
                    c.circle((x, y), 0.13, fill=tint(OIL, 0.4) if i == 1 else "white", color=OIL if i == 1 else "ink", width=0.8)
            words(c, X[j] + W / 2, Y[i] + 0.35, CELL[i][j])
