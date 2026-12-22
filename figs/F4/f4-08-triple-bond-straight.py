"""F4, Chapter 8, fig:chn-triple. Ethyne and but-2-yne: the two carbons of a triple bond and their neighbours lie on one line."""

import numpy as np
from _f4_chain import CHAIN, WHERE, page, skeleton
from _f4_skel import sticks

from chb.figlib import FULL, figure, models, molecules

COLOURS = "real"
TWO = ((molecules.structure("structures/ethyne.yaml"), "ethyne", 3.2, 90), (molecules.structure("structures/but-2-yne.yaml"), "but-2-yne", 9.6, 90))


def straight(mol):
    """The four atoms round the triple bond in the places of the record: how far they lie from one line, in angstroms."""
    full, xyz = models.mo.solid(mol)
    q = np.asarray(xyz, float)
    b = next(b for b in full.bonds if b.order == 3)
    u = (q[b.b] - q[b.a]) / np.linalg.norm(q[b.b] - q[b.a])
    near = [n - 1 for i in (b.a, b.b) for n in full.neighbours(i + 1)]
    return max(np.linalg.norm(np.cross(q[n] - q[b.a], u)) for n in near), len(set(near))


for mol, *_ in TWO:
    off, count = straight(mol)
    assert count == 4 and off < 0.05, off


@figure("f4-08-triple-bond-straight", size=(FULL, 2.1), aspect="auto", kind="structure",
        alt="Models and skeletons of ethyne and but-2-yne. In ethyne two hydrogens and two carbons lie on one line. In but-2-yne the four "
            "carbons lie on one line. A dashed line runs above each model.")
def triple_bond_straight(c):
    page(c, FULL, 2.1)
    for mol, name, x, turn in TWO:
        full, xyz = models.mo.solid(mol)
        b = next(b for b in full.bonds if b.order == 3)
        u = np.asarray(xyz[b.b], float) - np.asarray(xyz[b.a], float)
        best = min(range(0, 180, 2), key=lambda t: abs(level(u, t)))
        sticks(c, mol, (x, 3.7), scale=0.78, turn=best)
        if name == "ethyne":
            ethyne(c, x)
        else:
            d = skeleton(c, mol, (x, 1.6), bond=0.95)
            for n in range(1, 5):
                p = d.atom(n)
                c.text((p[0], p[1] + 0.33), rf"\textbf{{{n}}}", color=WHERE)
        c.text((x, 0.6), rf"\strut {name}", color=CHAIN)


def level(u, t):
    """How far a direction leaves the horizontal of the page after a turn."""
    return models.view(np.array([[0.0, 0.0, 0.0], u]), t, 0)[1][1]


def ethyne(c, x):
    c.label((x, 1.6), r"\mathrm{H{-}C{\equiv}C{-}H}", pos="center", math=True)
