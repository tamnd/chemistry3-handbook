"""Shared by the figures of the problems of F4 Chapter 12: a small molecule drawn from its line, with the angles of its bonds,
and the lines that a problem and its answer both show. One unit of the canvas is one centimetre."""

import numpy as np
from _f4_12 import code, page, skeleton, tint

from chb import molecule as mole
from chb.figlib import molecules


def drawn(line, angles):
    """The molecule of a line. angles has the direction of the bond that leads to each atom after the first one."""
    mol = mole.read(line)
    xy = [np.zeros(2)]
    for k, deg in enumerate((float(x) for x in angles.split()), 2):
        before = max(b for b in mol.neighbours(k) if b < k)
        xy.append(xy[before - 1] + np.array([np.cos(np.radians(deg)), np.sin(np.radians(deg))]))
    assert len(xy) == len(mol.atoms), line
    for b in mol.bonds:
        assert abs(np.hypot(*(xy[b.a] - xy[b.b])) - 1) < 0.01, line
    mol.xy = [tuple(p) for p in xy]
    return mol


# letter: the line, the angles for a drawing or None for a record, the formula, and the name of the molecule
TEN = {
    "a": ("CCCO", "30 -30 30", "C3H8O", "propan-1-ol"),
    "b": ("CC(C)C", "30 90 -30", "C4H10", "2-methylpropane"),
    "c": ("CCC(=O)C", "30 -30 -90 30", "C4H8O", "butanone"),
    "d": ("NCC(=O)O", "30 -30 -90 30", "C2H5NO2", "glycine"),
    "e": ("C1CCCC1", "0 72 144 216", "C5H10", "cyclopentane"),
    "f": ("OC(=O)CC(O)C(=O)O", "30 90 -30 30 90 -30 -90 30", "C4H6O5", "malic acid"),
    "g": ("Oc1ccccc1C(=O)O", None, "C7H6O3", "salicylic acid"),
    "h": ("CC(C)CCOC(C)=O", "30 90 -30 30 -30 30 -30 90", "C7H14O2", "3-methylbutyl"),
    "i": ("OCc1ccccc1", None, "C7H8O", "benzyl alcohol"),
    "j": ("C[C@H](O)C(=O)O", "30 90 -30 -90 30", "C3H6O3", "L-lactic acid"),
}
# the five molecules C4H10O, with the lines of the problem that mean them
SAME = {
    "butan-1-ol": ("CCCCO", "30 -30 30 -30", {1: "CCCCO", 2: "C(CCO)C", 11: "C(O)CCC"}),
    "2-methylpropan-1-ol": ("CC(C)CO", "30 90 -30 30", {3: "OCC(C)C", 7: "C(C)(CO)C"}),
    "2-methylpropan-2-ol": ("CC(C)(C)O", "0 90 -90 0", {4: "CC(C)(C)O", 10: "OC(C)(C)C"}),
    "butan-2-ol": ("CCC(C)O", "30 -30 30 -90", {5: "CCC(C)O", 8: "OC(C)CC", 12: "CC(CC)O"}),
    "diethyl ether": ("CCOCC", "30 -30 30 -30", {6: "CCOCC", 9: "C(C)OCC"}),
}


def kind(mol):
    """The same tuple for the same molecule, for small molecules without rings: each atom with its neighbours, three times over."""
    marks = [(a.symbol, a.h) for a in mol.atoms]
    for _ in range(3):
        marks = [(m, tuple(sorted((marks[j - 1] for j in mol.neighbours(i + 1)), key=repr))) for i, m in enumerate(marks)]
    return tuple(sorted(marks, key=repr))


for _name, (_line, _angles, _all) in SAME.items():
    assert all(kind(mole.read(w)) == kind(mole.read(_line)) for w in _all.values()), _name
assert len({kind(mole.read(v[0])) for v in SAME.values()}) == len(SAME)

__all__ = ["SAME", "TEN", "code", "drawn", "molecules", "page", "skeleton", "tint"]
