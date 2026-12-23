"""B1, Chapter 1, fig:cel-size: the still picture of interactive/cell-size. A hundred copies in cells of four volumes, drawn as balls
to one scale. The dots are much larger than the molecules."""

import math

import numpy as np
from _b1 import PROTEIN, STRUT, page
from _b1_01 import bar
from _b1_numbers import NA

from chb.figlib import FULL, figure

S = 0.31                                              # cm for 1 µm
CELLS = [(1, "170 nmol/L", 1.1), (10, "17 nmol/L", 3.5), (100, "1.7 nmol/L", 6.2), (2000, "0.083 nmol/L", 10.6)]
for v, said, _ in CELLS:
    assert abs(100 / NA / (v * 1e-15) * 1e9 / float(said.split()[0]) - 1) < 0.03


def wide(v):
    """The width of a ball of v femtolitres in micrometres."""
    return (6 * v / math.pi) ** (1 / 3)


@figure("b1-01-cell-size-slider", size=(FULL, 2.55), kind="particles",
        alt="Four round cells to one scale, each with one hundred dots. 1 fL: a tiny ball, dark with dots, 170 nmol/L. 10 fL: 17 nmol/L. 100 fL: 1.7 nmol/L. 2000 fL: a large ball with dots far apart, 0.083 nmol/L.")
def f(c):
    page(c, FULL, 2.55)
    rng, low = np.random.default_rng(8), 1.35
    for v, said, x in CELLS:
        r = wide(v) / 2 * S
        y = low + r
        c.circle((x, y), r, n=80, fill="#EEF5FB", color="ink", width=0.9)
        for _ in range(100):                          # even in the ball: the third power of the distance is even
            d = (r - 0.03) * rng.uniform() ** (1 / 3)
            z, a = rng.uniform(-1, 1), rng.uniform(0, 2 * math.pi)
            q = d * math.sqrt(1 - z * z)
            c.circle((x + q * math.cos(a), y + d * z), 0.03 if v > 5 else 0.02, n=8, fill=PROTEIN, color=None)
        c.text((x, 1.0), STRUT + f"{v} fL")
        c.text((x, 0.5), STRUT + said)
    bar(c, 1.0, 5.9, 5 * S, "5 µm")
