"""O1, Chapter 6, fig:mir-answer-medicine. The four forms of sertraline: diagonals are enantiomers, sides are diastereomers."""

import dataclasses

from _o1_06 import IN, OTHER, link, mid, named, page, words

from chb.figlib import FULL, figure, molecules

ONES = {"1": 2, "4": 5}                                  # the places of carbon 1 (with N) and carbon 4 in the list of atoms


def form(letters):
    """Sertraline with the two letters: the record is S and S, and each R changes the hand of its centre."""
    mol = molecules.structure("structures/sertraline.yaml")
    atoms = list(mol.atoms)
    for (_, i), letter in zip(ONES.items(), letters, strict=True):
        order, sign = atoms[i].stereo
        if letter == "R":
            atoms[i] = dataclasses.replace(atoms[i], stereo=(order, -sign))
    return dataclasses.replace(mol, atoms=type(mol.atoms)(atoms))


@figure("o1-06-answer-forms", size=(FULL, 3.55), aspect="auto", kind="structure",
        alt="Four drawings of sertraline in a square: (1S,4S) and (1S,4R) above, (1R,4S) and (1R,4R) below. Thick arrows along the diagonals mean "
            "enantiomers, broken arrows along the sides mean diastereomers.")
def forms(c):
    page(c, FULL, 3.55)
    at = {"SS": (2.6, 6.85), "SR": (10.85, 6.85), "RS": (2.6, 2.35), "RR": (10.85, 2.35)}
    for k, (x, y) in at.items():
        mid(c, form(k), x, y, 0.52)
        words(c, x, y - 1.95, named(f"1{k[0]},4{k[1]}"))
    spot = {k: (x, y, 4.3, 3.6) for k, (x, y) in at.items()}
    for a, b in (("SS", "RR"), ("SR", "RS")):
        link(c, spot[a], spot[b], colour=OTHER, width=2.0, back=True)
    link(c, spot["SS"], spot["SR"], "diastereomers", colour=IN, width=1.1, dash="dashed", back=True)
    link(c, spot["RS"], spot["RR"], "diastereomers", side=-1, colour=IN, width=1.1, dash="dashed", back=True)
    beside = {k: (x - 1.45, y, 1.0, 3.1) for k, (x, y) in at.items()}     # left of the names
    for a, b in (("SS", "RS"), ("SR", "RR")):
        link(c, beside[a], beside[b], colour=IN, width=1.1, dash="dashed", back=True)
    words(c, 6.73, 3.55, "enantiomers", OTHER)
    c.fixed = 0
