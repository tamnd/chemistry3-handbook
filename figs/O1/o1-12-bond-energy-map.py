"""O1, Chapter 12, fig:rad-bond-energy-map. Propene and toluene with a number at each kind of bond, in kJ/mol."""

import numpy as np
from _o1_12 import KJ, WRONG, hydrogens, page, put, skeletal, tint, words

from chb.figlib import FULL, figure

H = 2.75


@figure("o1-12-bond-energy-map", size=(FULL, H), aspect="auto", kind="structure",
        alt="Two molecules with the energy of their bonds in kilojoules per mole. Propene: 372 for a hydrogen on the end carbon beside the "
            "double bond, marked as the weakest, 424 for the single bond between carbons, 463 for a hydrogen on the double bond. Toluene: 376 "
            "for a hydrogen of the methyl group, marked as the weakest, 433 between ring and methyl, 472 for a hydrogen of the ring.")
def bond_energy_map(c):
    page(c, FULL, H)
    d = put(c, lambda cc, p: skeletal(cc, "propene", p, bond=1.75, h=(1, 2, 3), letters="all"), 0.9, 3.6)
    e = put(c, lambda cc, p: skeletal(cc, "toluene", p, bond=1.35, h=(1, 4), letters=(1,)), 7.6, 3.7)
    tag(c, d, 0, first(d, 0, 0), "allylic-H", weakest=True)
    tag(c, d, 0, 1, "propene C-C", off=-0.42)
    tag(c, d, 2, first(d, 2, 0), "vinyl-H")
    tag(c, e, 0, first(e, 0, 0), "benzylic-H", weakest=True)
    tag(c, e, 0, 1, "toluene C-C", off=-0.42)
    tag(c, e, 3, first(e, 3, 0), "phenyl-H")
    words(c, (d.box[0] + d.box[2]) / 2, 0.4, "propene")
    words(c, (e.box[0] + e.box[2]) / 2, 0.4, "toluene")


def first(d, carbon, k):
    """The k-th hydrogen of a carbon."""
    return [i for i, j, _ in hydrogens(d) if j == carbon][k]


def tag(c, d, i, j, name, weakest=False, off=0.0):
    """The number of a bond in a small white box on its middle, or beside it."""
    x, y = (np.asarray(d.at[i]) + np.asarray(d.at[j])) / 2
    dx, dy = np.asarray(d.at[j]) - np.asarray(d.at[i])
    x, y = x - off * dy / np.hypot(dx, dy), y + off * dx / np.hypot(dx, dy)
    colour = WRONG if weakest else "muted"
    c.rounded_rect(x - 0.42, y - 0.23, x + 0.42, y + 0.23, 0.08, fill=tint(WRONG, 0.85) if weakest else "white", color=colour, width=1.3 if weakest else 0.6)
    words(c, x, y, str(KJ[name]))
