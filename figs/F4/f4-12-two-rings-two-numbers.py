"""F4, Chapter 12, fig:smi-two-rings. Naphthalene has two bonds more than a chain, so two bonds are cut."""

import numpy as np
from _f4_12 import COUNT, MARK, graph, line, molecules, page, skeleton, text, trail, write

from chb import molecule as mole
from chb.figlib import FULL, figure

REC = molecules.structure("structures/naphthalene.yaml")
# The record has small letters, which do not say where the double bonds are. The walk is the line of PubChem.
LINE = write(REC, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], cuts=[(1, 10), (4, 9)])


@figure("f4-12-two-rings-two-numbers", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="Left the skeleton of naphthalene. In the middle its ten carbons with a walk of nine arrows round the outside. Two bonds are cut: one in the "
            "outer edge, with the digit 1 at both ends, and the shared bond in the middle, with the digit 2. Right the line with two arcs that "
            "join the equal digits.")
def two_rings(c):
    page(c, FULL, 1.95)
    skeleton(c, REC, (1.5, 2.85), bond=0.8)
    c.text((1.5, 0.35), r"\strut naphthalene", color="mutedtext")
    g = graph(c, REC, (5.5, 2.85), bond=1.05, r=0.22, cuts=[(1, 10), (4, 9)])
    trail(c, g, LINE, off=0.17, numbers=False, width=1.5)
    for (a, b), n in (((1, 10), "1"), ((4, 9), "2")):
        u, v = np.asarray(g.atom(a)), np.asarray(g.atom(b))
        d = (v - u) / np.hypot(*(v - u))
        side = np.array([-d[1], d[0]])
        for p in (0.36, 0.64):
            c.text(u + p * (v - u) + 0.26 * side, n, color=COUNT if n == "1" else MARK)
    c.text((5.5, 0.35), r"\strut 9 bonds walked, 2 cut", color="mutedtext")
    col = {"1": COUNT, "2": MARK}
    at = line(c, 10.75, 2.45, LINE, pitch=0.27, centre=True, shade=lambda t: col[t.text] if t.kind == "ring" else "ink")
    for n, y in (("2", 3.15), ("1", 3.7)):
        i, j = [k for k, t in enumerate(LINE) if t.kind == "ring" and t.text == n]
        c.path([(at[i], 2.75), (at[i], y), (at[j], y), (at[j], 2.75)], color=col[n], width=1.1)
    c.text((10.75, 0.35), r"\strut two pairs of numbers", color="mutedtext")


assert mole.read(text(LINE)).formula == REC.formula
assert text(LINE) == "C1=CC=C2C=CC=CC2=C1"
