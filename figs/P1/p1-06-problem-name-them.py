"""P1, Chapter 6, fig:orb-problem-name-them. Four slices through orbitals of the fourth level and of the third, without names."""

import math

import numpy as np
from _p1_06 import A0, page, speckle
from _p1_06d import MINUS, PLUS, slice_dots

from chb import orbitals
from chb.figlib import FULL, figure

SET = (("A", 4, 0, 0, 1800), ("B", 3, 1, 0, 1080), ("C", 4, 2, -1, 1600), ("D", 4, 1, 1, 1750))


def round_nodes(n, l):
    f = orbitals.radial(n, l, np.linspace(0.01, 40, 8000))
    return int(np.count_nonzero(np.sign(f[1:]) != np.sign(f[:-1])))


assert [(round_nodes(n, l), l) for _, n, l, _, _ in SET] == [(3, 0), (1, 1), (1, 2), (2, 1)]
assert abs(A0 - 52.918) < 1e-3


@figure("p1-06-problem-name-them", size=(FULL, 1.6), kind="orbital", aspect="auto",
        alt="Four slices through clouds in two colours, each on its own scale. A: round, with four rings one in the other. B: two halves above and "
            "below, each with a small inner part of the other colour. C: four leaves with a small inner part of the other colour in each. D: two halves left "
            "and right, each with three parts.")
def names(c):
    page(c, 13.46, 4.05)
    for k, (word, n, l, m, edge) in enumerate(SET):
        x, y, s = 1.75 + 3.32 * k, 2.3, 1.55 / edge
        turn = word == "D"                                      # the slice of 4p along z, turned by a quarter
        pts = slice_dots(n, l, 0 if turn else m, 1500)
        for sign, colour in ((1, PLUS), (-1, MINUS)):
            keep = [(b, a) if turn else (a, b) for a, b, q in pts if q == sign and math.hypot(a, b) < edge]
            speckle(c, ((x + s * a, y + s * b) for a, b in keep), colour=colour, size=0.95)
        c.text((x, 0.3), word, pos="center", gap=0)
