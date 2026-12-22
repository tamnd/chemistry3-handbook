"""F1, Chapter 1, fig:uni-water-three-views. A still glass, a molecule that wanders, and the value with its unit."""

import math

import numpy as np
from _f1_01 import NUMBER, UNIT, WATER, WHOLE, glass

from chb.figlib import FULL, figure
from chb.figlib import chem as ch


@figure("f1-01-water-three-views", size=(FULL, 2.4), panels=3, kind="three-views",
        alt="Three views of water. What you see: a glass in which nothing moves. What the particles do: one red molecule on a path "
            "with many bends among its neighbours. What the symbols say: D is 2.296, the number, times ten to the minus nine square "
            "metres per second, the unit.")
def water_three_views(see, do, symbols):
    ch.three_views(see, do, symbols, height=9)
    glass(see, 2.7, 1.6, 4.6, 6.0, 4.3)
    see.segment((1.2, 1.55), (8.8, 1.55), color="muted", width=2.0)
    rng = np.random.default_rng(5)
    angles = np.random.default_rng(12).uniform(0, 2 * math.pi, 34)
    walk = np.vstack([[0, 0], np.cumsum(0.8 * np.column_stack([np.cos(angles), np.sin(angles)]), axis=0)])
    walk = walk - (walk.min(axis=0) + walk.max(axis=0)) / 2 + (5, 4.6)
    assert 1 < walk.min() and walk.max() < 9
    points = []
    for p in rng.uniform((0.8, 1.2), (9.2, 8.0), size=(4000, 2)):
        if all(math.dist(p, q) > 0.95 for q in points) and math.dist(p, walk[-1]) > 1.0:
            points.append(p)
            do.circle(tuple(p), 0.36, fill=WATER, color="#A9C6DC", width=0.6)
    do.path([tuple(p) for p in walk], color=UNIT, width=1.0)
    do.circle(tuple(walk[-1]), 0.42, fill=UNIT, color="ink", width=0.7)
    symbols.text((5, 7.0), "$D =$", pos="center", color=WHOLE)
    symbols.text((5, 5.5), "2.296", pos="center", color=NUMBER)
    symbols.text((5, 4.6), r"$\times$", pos="center")
    symbols.text((5, 3.7), r"$10^{-9}$ m²/s", pos="center", color=UNIT)
    symbols.text((5, 1.9), "number times unit", pos="center")
