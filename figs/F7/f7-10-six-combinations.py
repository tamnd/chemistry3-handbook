"""F7, Chapter 10, fig:cmb-six-combinations. The six combinations of benzene in space, with their levels."""

import math

import numpy as np
from _f7_10 import DARK, atom, bond, lobe, page, paint, polar, shelf, small_row, spot3
from chb.figlib import FULL, figure

FLOORS = [("A2u", [(1, 1, 1, 1, 1, 1)], r"\alpha + 2\beta"), ("E1g", [(2, 1, -1, -2, -1, 1), (0, 1, 1, 0, -1, -1)], r"\alpha + \beta"),
          ("E2u", [(2, -1, -1, 2, -1, -1), (0, 1, -1, 0, 1, -1)], r"\alpha - \beta"), ("B2g", [(1, -1, 1, -1, 1, -1)], r"\alpha - 2\beta")]
RING = [(*polar(1.4, 60 * k), 0) for k in range(6)]


def nodes(values):
    """The angles of the lines on which the pattern changes its sign: through an atom with a zero, or through the middle of a bond."""
    out = {60 * k % 180 for k, x in enumerate(values) if x == 0}
    out |= {(60 * k + 30) % 180 for k in range(6) if values[k] * values[(k + 1) % 6] < 0}
    return sorted(out)


@figure("f7-10-six-combinations", size=(FULL, 3.55), kind="orbital",
        alt="Six rings of benzene in space on four floors, with a drop above and below each carbon atom. Lowest floor: all six upper halves have plus, no line. Second floor: two rings, each with one line where the sign changes. Third floor: two rings, each with two lines. Top floor: one ring with three lines, the signs alternate. At the right stand the levels alpha plus 2 beta, alpha plus beta, alpha minus beta and alpha minus 2 beta.")
def six(c):
    page(c, FULL, 3.55)
    for k, (name, sets, energy) in enumerate(FLOORS):
        y = 1.05 + 2.27 * k
        for j, values in enumerate(sets):
            assert [round(values[i - 1] + values[(i + 1) % 6] - (2, 1, -1, -2)[k] * values[i], 9) for i in range(6)] == [0] * 6
            assert len(nodes(values)) == k
            v = (18, 26, 0.68, (4.5 + (4.0 * (j - 0.5) if len(sets) > 1 else 0), y))
            big = math.sqrt(sum(x * x for x in values))
            parts = [q for i in range(6) for q in bond(c, v, RING[i], RING[(i + 1) % 6], width=1.8) + atom(c, v, RING[i], r=0.05)]
            for a in nodes(values):
                p, q = (spot3((*polar(2.35, a + s), 0), v)[0] for s in (0, 180))
                parts.append((-90, lambda p=p, q=q: c.segment(p, q, color="muted", width=1.1)))
            for p, x in zip(RING, values, strict=True):
                for side in (1, -1) if x else ():
                    parts += lobe(c, v, p, (0, 0, side), 2.0 * abs(x) / big + 0.12, 1 if side * x > 0 else -1, 0.36, size=None, opacity=0.85)
            paint(parts)
        c.label((0.55, y), small_row(name), pos="center")
        many = len(sets)
        shelf(c, 9.7 if many == 2 else 10.2, y, 1.9 if many == 2 else 0.9, many=many, electrons=2 * many if k < 2 else 0, color=DARK)
        c.label((11.9, y), energy, pos="right", gap=0, size="small")
    c.arrow((9.3, 0.6), (9.3, 8.6), color="muted", width=0.9)
    c.label((9.15, 8.5), "E", pos="left", gap=0)
    assert np.isclose(sum(x * x for x in FLOORS[1][1][0]), 12)
