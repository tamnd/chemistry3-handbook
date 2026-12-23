"""O1, Chapter 14, fig:map-cut-here. Four targets, and the bonds that a reaction of this volume can make."""

import numpy as np
from _o1_14 import WRONG, mol, page, words

from chb.figlib import FULL, figure

H = 2.5
#            record, place, words, the bonds that can be cut
TARGETS = [("1-methoxybutane", (0.7, 4.9), "an ether", 2), ("pentanenitrile", (7.6, 4.9), "a nitrile", 1),
           ("hex-2-yne", (0.7, 1.75), "an alkyne", 2), ("oxolane", (9.0, 1.75), "a ring with oxygen", 2)]


def cuts(d):
    """The bonds beside the group: C-O of an ether, and the single bond of a carbon atom with a triple bond."""
    mol = d.mol
    out = []
    for b in mol.bonds:
        ends = [mol.atoms[b.a], mol.atoms[b.b]]
        triple = [any(o.order == 3 and i in (o.a, o.b) for o in mol.bonds) for i in (b.a, b.b)]
        if b.order == 1 and ({"C", "O"} == {a.symbol for a in ends} or sum(triple) == 1):
            out.append((d.atom(b.a + 1), d.atom(b.b + 1)))
    return out


@figure("o1-14-cut-here", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Four skeletal formulas with short broken lines across some bonds. 1-Methoxybutane is cut at both C-O bonds. "
            "Pentanenitrile is cut between the chain and the carbon atom of the CN group. Hex-2-yne is cut on both sides of the "
            "triple bond. Oxolane, the ring of five with oxygen, is cut at both C-O bonds.")
def cut_here(c):
    page(c, FULL, H)
    for name, (x, y), say, n in TARGETS:
        d = mol(c, name, x, y, 0.95)
        found = cuts(d)
        if len(found) != n:
            raise ValueError(f"{name}: {len(found)} bonds to cut, and {n} were expected")
        for p, q in found:
            m, v = (p + q) / 2, (q - p) / np.linalg.norm(q - p)
            w = np.array([-v[1], v[0]]) * 0.45
            c.segment(m - w, m + w, color=WRONG, width=1.5, dash="dashed")
        words(c, (d.box[0] + d.box[2]) / 2, d.box[1] - 0.6, say, "mutedtext")
