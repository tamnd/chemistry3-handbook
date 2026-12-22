"""F4, Chapter 12, fig:smi-caffeine. The whole walk through caffeine, with two cuts, and the line under it."""

import numpy as np
from _f4_12 import COUNT, MARK, graph, line, molecules, page, text, trail, write

from chb.figlib import FULL, figure

CAFFEINE = molecules.structure("structures/caffeine.yaml")
CUTS = {(2, 6): "1", (5, 13): "2"}
LINE = write(CAFFEINE, [1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 14, 10], cuts=CUTS)
assert text(LINE) == "CN1C=NC2=C1C(=O)N(C(=O)N2C)C"


@figure("f4-12-caffeine-walk", size=(FULL, 3.1), aspect="auto", kind="drawing",
        alt="The fourteen atoms of caffeine with a walk of thirteen arrows. It goes from a methyl group to a nitrogen, round the ring of five, "
            "then round the ring of six with two short side trips to oxygens and one to a methyl group, and ends at the last methyl group. "
            "Two bonds are cut, and their ends have the digits 1 and 2. Under the picture stands the whole line, and under each atom its place in the walk.")
def caffeine_walk(c):
    page(c, FULL, 3.1)
    g = graph(c, CAFFEINE, (6.7, 4.75), bond=1.15, r=0.24, cuts=CUTS)
    trail(c, g, LINE, off=0.19, width=1.6, mol=CAFFEINE)
    mid = {(2, 6): (3, 4), (5, 13): (7, 9)}
    for (a, b), n in CUTS.items():
        u, v = np.asarray(g.atom(a)), np.asarray(g.atom(b))
        d = (v - u) / np.hypot(*(v - u))
        side = np.array([-d[1], d[0]])
        inner = np.mean([g.atom(k) for k in mid[a, b]], axis=0) - (u + v) / 2
        side *= np.sign(side @ inner)
        for p in (0.34, 0.66):
            c.text(u + p * (v - u) + 0.26 * side, n, color=COUNT)
    at = line(c, 6.7, 1.2, LINE, pitch=0.44, size="large", centre=True)
    for x, t in zip(at, LINE, strict=True):
        if t.kind == "atom":
            c.text((x, 0.6), str(t.step), color=MARK, size="footnotesize")
