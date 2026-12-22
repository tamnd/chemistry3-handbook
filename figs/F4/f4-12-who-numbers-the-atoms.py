"""F4, Chapter 12, fig:smi-who. Caffeine with the numbers of its name and with the numbers of its InChI."""

import numpy as np
from _f4_12 import COUNT, MARK, graph, molecules, numbered, outside, page

from chb.figlib import FULL, figure

CAFFEINE = molecules.structure("structures/caffeine.yaml")
INCHI = "InChI=1S/C8H10N4O2/c1-10-4-9-6-5(10)7(13)12(3)8(14)11(6)2/h4H,1-3H3"
OURS = numbered(INCHI, CAFFEINE)


def by_name():
    """The places of the name, from 1 at a nitrogen of the large ring to 9. The methyl groups and oxygens have none."""
    mol = CAFFEINE
    small = next(a for a in OURS if mol.atoms[a - 1].symbol == "C" and mol.atoms[a - 1].h == 1)
    c4 = {OURS[a]: a for a in OURS}
    # along the ring: N1 C2 N3 C4 C5 C6 N7 C8 N9 in the numbers of the InChI
    ring = [12, 8, 11, 6, 5, 7, 10, 4, 9]
    assert c4[4] == small
    out = {c4[k]: n for n, k in enumerate(ring, 1)}
    for a, b in ((1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 1), (5, 7), (7, 8), (8, 9), (9, 4)):
        assert c4[ring[b - 1]] in mol.neighbours(c4[ring[a - 1]])
    met = {out[b] for a in OURS if mol.atoms[a - 1].h == 3 for b in mol.neighbours(a)}
    oxo = {out[b] for a in OURS if mol.atoms[a - 1].symbol == "O" for b in mol.neighbours(a)}
    assert (met, oxo) == ({1, 3, 7}, {2, 6})
    return out


@figure("f4-12-who-numbers-the-atoms", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="Caffeine twice as points and lines. Left, the nine atoms of the two rings have the numbers of the name, with methyl groups at "
            "1, 3 and 7. Right, all fourteen atoms have the numbers of the InChI: the eight carbons 1 to 8, the four nitrogens 9 to 12, the two oxygens 13 and 14.")
def who_numbers(c):
    page(c, FULL, 2.45)
    for x, table, colour, words in ((3.4, by_name(), COUNT, "the numbers of the name"), (10.05, OURS, MARK, "the numbers of the InChI")):
        g = graph(c, CAFFEINE, (x, 3.55), bond=1.0, r=0.22)
        spots = outside(CAFFEINE, np.asarray(g.at), g.r, off=0.19)
        for a, n in table.items():
            c.text(spots[a - 1], str(n), color=colour, size="footnotesize")
        c.text((x, 0.4), rf"\strut {words}", color="mutedtext")
    c.segment((6.73, 0.4), (6.73, 5.9), color="light", width=0.8)
