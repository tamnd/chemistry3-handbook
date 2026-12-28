"""B3, Chapter 3, fig:pkg-check-lk. Three pairs of closed lines with their directions: A has one crossing +1 and one -1, B has two of +1, C has four of +1. The signs are left out, for the reader has to find them."""

import math

import numpy as np
from _b3 import DNA, PHOSPHORUS, page
from _b3_01 import words
from _b3_03 import tangle, way
from chb.figlib import FULL, figure

T = np.linspace(0, 2 * math.pi, 400, endpoint=False) + 0.01


def oval(x, a, b, z, back=False):
    t = -T if back else T
    return np.stack([x + a * np.cos(t), b * np.sin(t), z(t)], axis=1)


PAIRS = (("A", 2.25, 0, oval(-0.65, 1.15, 1.15, lambda t: 0 * t), oval(0.65, 1.15, 1.15, lambda t: 0 * t + 1, True)),
         ("B", 6.7, 2, oval(-0.65, 1.15, 1.15, lambda t: 0 * t), oval(0.65, 1.15, 1.15, lambda t: np.sin(t), True)),
         ("C", 11.15, 4, oval(0, 1.6, 0.75, lambda t: 0 * t), oval(0, 0.75, 1.4, lambda t: -np.sin(2 * t), True)))


@figure("b3-03-check-count-lk", size=(FULL, 1.65), aspect="auto", kind="drawing",
        alt="Three pairs of closed lines with arrows, A to C. In A the orange ring lies on the blue one at both crossings. In B it passes over at the upper crossing and under at the lower one. In C two ovals cross at four places, over and under in turn.")
def count_lk(c):
    page(c, FULL, 1.65)
    for name, x, total, one, two in PAIRS:
        def at(p, x=x):
            return x + p[0], 2.35 + p[1]
        marks = tangle(c, [(one, DNA), (two, PHOSPHORUS)], at, width=2.8)
        if sum(m[-1] for m in marks) != total:
            raise ValueError(f"{name} has the sum {sum(m[-1] for m in marks)}")
        way(c, one, 195, at, DNA)
        way(c, two, 5 if name != "C" else 95, at, PHOSPHORUS)
        words(c, x, 0.4, rf"\textbf{{{name}}}")
