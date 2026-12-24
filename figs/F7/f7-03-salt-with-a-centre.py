"""F7, Chapter 3, fig:fbd-salt. A piece of rock salt before and after the inversion at the ion in the middle."""

import itertools

import numpy as np
from _f7 import _spot
from _f7_03 import INVERSION, page

from chb.figlib import FULL, elements, figure

COLOURS = "real"
IONS = {p: "Na" if sum(p) % 2 == 0 else "Cl" for p in itertools.product((-1, 0, 1), repeat=3)}
MARKS = {(1, 0, 0): "1", (-1, 0, 0): "1'", (0, 1, 0): "2", (0, -1, 0): "2'", (0, 0, 1): "3", (0, 0, -1): "3'"}


@figure("f7-03-salt-with-a-centre", size=(FULL, 2.9), kind="crystal",
        alt="Two pictures of a cube of 27 ions of rock salt, sodium and chloride in turn. The six chloride ions around the sodium ion in the middle have the numbers 1, 1 prime, 2, 2 prime, 3 and 3 prime, and equal numbers stand opposite to each other. In the right picture, after the inversion, each number has changed places with its partner, and the ions look the same.")
def salt(c):
    page(c, FULL, 2.9)
    assert all(IONS[p] == IONS[tuple(-q for q in p)] for p in IONS)             # the inversion carries each ion onto one of its kind
    for x, sign, words in ((3.0, 1, "the piece"), (10.4, -1, "after the inversion")):
        v = (27, 19, 1.62, (x, 4.05))
        items = []
        for p, symbol in IONS.items():
            q = tuple(sign * k for k in p)                                      # where the ion at p goes
            (at, depth) = _spot(q, *v)
            items.append((depth, "ion", at, symbol, MARKS.get(p)))
            for k in range(3):
                r = np.array(p) + np.eye(3, dtype=int)[k]
                if r[k] <= 1:
                    a, b = _spot(p, *v), _spot(r, *v)
                    a0, b0 = np.array(a[0]), np.array(b[0])
                    cut = 0.26 * (b0 - a0) / np.linalg.norm(b0 - a0)            # the line stops at the balls
                    items.append(((a[1] + b[1]) / 2, "line", a0 + cut, b0 - cut, None))
        for _, kind, a, b, mark in sorted(items, key=lambda t: t[0]):
            if kind == "line":
                c.segment(a, b, color="light", width=1.1)
                continue
            elements.atom(c, a, b, 0.27 if mark else 0.2, show="none")
            if mark:
                c.label(a, mark, pos="center", size="small")
        middle = _spot((0, 0, 0), *v)[0]
        c.circle(middle, 0.34, color=INVERSION, width=1.8)
        c.text((x, 0.95), words)
    c.arrow((6.2, 4.05), (7.2, 4.05), color=INVERSION, width=2.0)
    c.label((6.7, 4.45), "i", pos="center", color=INVERSION)
    for x, s, words in ((5.05, "Na", "sodium ion"), (8.0, "Cl", "chloride ion")):
        elements.atom(c, (x - 0.1, 0.33), s, 0.17, show="none")
        c.text((x + 0.2, 0.33), words, pos="right", gap=0, size="small")
