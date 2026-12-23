"""O1, Chapter 3, fig:whe-answer-medicine. The medicine, the ion with its hydrogen bond, and the ion with two charges."""

from _o1_03 import RIGHT, molecules, page, put, way, words

from chb import molecule as mo
from chb.figlib import FULL, figure

ACID = molecules.structure("structures/salicylic-acid.yaml")


def ion(smiles):
    """The drawing of the acid with its atoms in the same places, after a proton has left."""
    mol = mo.read(smiles)
    mol.xy = list(ACID.xy)
    assert [a.symbol for a in mol.atoms] == [a.symbol for a in ACID.atoms]
    return mol


ONE, TWO = ion("O=C([O-])c1ccccc1O"), ion("O=C([O-])c1ccccc1[O-]")
SIZE = 0.92
assert (ONE.charge, TWO.charge) == (-1, -2)


def bound(cc, p):
    """The first ion, with the hydrogen of the group O-H on the line to the oxygen atom of COO."""
    full = ONE.with_hydrogens((10,))
    (ax, ay), (bx, by) = full.xy[9], full.xy[2]
    n = ((bx - ax) ** 2 + (by - ay) ** 2) ** 0.5
    full.xy = [*ONE.xy, (ax + 0.72 * (bx - ax) / n, ay + 0.72 * (by - ay) / n)]
    return molecules.skeletal(cc, full, p, bond=SIZE)


@figure("o1-03-answer-medicine-acid", size=(FULL, 2.05), kind="structure",
        alt="Three structures with arrows between them. First 2-hydroxybenzoic acid. Then, with 2.97 over the arrow, its ion: the group COO has a minus, and a dashed line "
            "goes from its oxygen atom to the hydrogen of the group O-H beside it. Then, with 13.6 over the arrow, the ion with a minus on both groups.")
def answer(c):
    page(c, FULL, 2.05)
    y = 2.75
    a = put(c, lambda cc, p: molecules.skeletal(cc, ACID, p, bond=SIZE), 0.1, y)
    way(c, 3.75, y - 0.3)
    words(c, 4.2, y + 0.1, "2.97")
    b = put(c, bound, 4.95, y)
    h, o = b.at[10], b.at[2]
    u = (o - h) / ((o - h) @ (o - h)) ** 0.5
    c.path([h + 0.2 * u, o - 0.4 * u], color=RIGHT, width=1.2, dash="dashed")
    way(c, 8.75, y - 0.3)
    words(c, 9.2, y + 0.1, "13.6")
    d = put(c, lambda cc, p: molecules.skeletal(cc, TWO, p, bond=SIZE), 9.8, y)
    for k, t in ((a, "whole acid"), (b, "a hydrogen bond"), (d, "two charges")):
        words(c, (k.box[0] + k.box[2]) / 2, 0.35, t, "mutedtext", size="footnotesize")
