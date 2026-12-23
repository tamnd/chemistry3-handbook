"""O1, Chapter 6, fig:mir-onto-itself. A molecule with its mirror image laid on it: 2-bromopropane matches, 2-bromobutane does not.
The places are those of the records, with the two halves of 2-bromopropane made equal."""

import numpy as np
from _o1_06 import grey, laid, page, rows, words

from chb.figlib import WIDE, figure, models, molecules

COLOURS = "real"


def heavy(name):
    """The record without hydrogen atoms, and the places of its atoms."""
    mol = molecules.structure(name)
    full, at = rows(mol)
    n = len(mol.atoms)
    assert all(a.symbol != "H" for a in full.atoms[:n]) and all(a.symbol == "H" for a in full.atoms[n:])
    return mol, at


def pair(name, partner):
    """The molecule, its places, the places of its mirror image after the best turn, and the misfit of the atoms that are not
    hydrogen. partner is the atom that each atom goes to."""
    mol, at = heavy(name)
    n = len(mol.atoms)
    at = at - at[:n].mean(axis=0)
    if partner != list(range(n)):                       # make the two halves of the record equal
        flip, _ = laid(at[:n], at[:n] * (-1, 1, 1), partner)
        at[:n] = (at[:n] + flip) / 2
    new, miss = laid(at[:n], at[:n] * (-1, 1, 1), partner)
    out = at.copy()
    out[:n] = new
    return mol, at, out, miss


@figure("o1-06-mirror-onto-itself", size=(WIDE, 2.3), aspect="auto", kind="molecule-3d",
        alt="Two pairs of models laid on each other. In 2-bromopropane each small ball of the mirror image sits in a large ball of the molecule. In "
            "2-bromobutane the small balls lie beside the large ones.")
def onto(c):
    page(c, WIDE, 2.3)
    best = {}
    for x, name, partner, turn, tilt in ((2.75, "2-bromopropane", [2, 1, 0, 3], 20, 25), (8.05, "2-bromobutane", [0, 1, 2, 3, 4], 25, 20)):
        path = "structures/2-bromopropane.yaml" if name == "2-bromopropane" else "structures/2-bromobutane.yaml"
        mol, at, image, miss = pair(path, partner)
        best[name] = miss
        ghost = models.pieces(c, mol, turn, tilt, 0.95, (x, 3.4), hydrogens=False, xyz=image, ghost=True)
        front = [(z + 0.6, draw) for z, draw in ghost]  # a small ball that sits in the middle of a large one stays in sight
        models.molecule(c, mol, turn=turn, tilt=tilt, scale=0.95, at=(x, 3.4), hydrogens=False, xyz=at, more=front)
        words(c, x, 1.15, name)
        grey(c, x, 0.62, f"like atoms are {miss:.2f} Å apart")
    assert best["2-bromopropane"] < 0.005 < 0.3 < best["2-bromobutane"], best
    c.segment((5.4, 0.4), (5.4, 5.4), color="light", width=0.8)


if __name__ == "__main__":
    print(np.round(pair("structures/2-bromobutane.yaml", [0, 1, 2, 3, 4])[1], 3))
