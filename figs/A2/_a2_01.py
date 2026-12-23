"""Helpers of A2, Chapter 1: the nine suspects of C3H6O and the seven of C4H10O with their numbers and names, the kinds of
carbon atoms, the crosses of the four clues for bottle A, and the lines of the carbon spectra.

    for n in NINE: suspect(c, record(n), ...)

The numbers of the nine are those of ex:clu-nine, and they stay the same in the whole chapter.
"""

from collections import defaultdict
from dataclasses import replace

from _a2 import CARBON, INFRARED, MASS, PROTON, STRUT

from chb.figlib import molecules

NINE = {1: "propanal", 2: "acetone", 3: "1e-prop-1-en-1-ol", 4: "prop-1-en-2-ol", 5: "prop-2-en-1-ol", 6: "methoxyethene",
        7: "cyclopropanol", 8: "oxetane", 9: "2-methyloxirane"}
NAMES = {1: "propanal", 2: "propanone", 3: "prop-1-en-1-ol", 4: "prop-1-en-2-ol", 5: "prop-2-en-1-ol", 6: "methoxyethene",
         7: "cyclopropanol", 8: "oxetane", 9: "2-methyloxirane"}
SEVEN = (("butan-1-ol", "butan-1-ol"), ("butan-2-ol", "butan-2-ol"), ("2-methylpropan-1-ol", "2-methylpropan-1-ol"),
         ("2-methylpropan-2-ol", "2-methylpropan-2-ol"), ("1-methoxypropane", "1-methoxypropane"),
         ("2-methoxypropane", "2-methoxypropane"), ("ethoxyethane", "ethoxyethane"))
# the four clues of bottle A and the suspects that each of them strikes out (ex:clu-nine-to-one)
CLUES = (("carbon", "two carbon lines", {1, 3, 4, 5, 6, 9}), ("infrared", "C=O band at 1715", {3, 4, 5, 6, 7, 8, 9}),
         ("infrared", "no wide OH band", {3, 4, 5, 7}), ("proton", "one proton line", {1, 3, 4, 5, 6, 7, 8, 9}))
# carbon lines in ppm with their heights: HMDB spectra 3273 and 4086, as PubChem gives them
LINES_A = ((206.55, 0.522), (30.81, 1.0))
LINES_B = ((203.21, 0.459), (37.28, 1.0), (6.04, 0.802))
KINDS = ("#0F6868", "#B45309", "#1D4ED8", "#BE123C")      # the first, second, third and fourth kind of carbon atom
RED = "#C30503"                                            # the letter O
# prop-1-en-2-ol has no places in space in its record: rdkit 2026.09.3, ETKDGv3 with seed 1, then MMFF94. Order C, C, O, C, then H.
ENOL = ((1.212, -0.232, -0.378), (-0.168, 0.232, -0.032), (-0.465, 1.508, -0.454), (-1.058, -0.515, 0.633), (1.957, 0.43, 0.075),
        (1.404, -1.25, -0.024), (1.353, -0.22, -1.464), (-1.374, 1.722, -0.188), (-0.809, -1.52, 0.96), (-2.052, -0.155, 0.871))


def record(name):
    """The path of a record, by the name of its file or by the number of a suspect."""
    return f"structures/{NINE.get(name, name)}.yaml"


def carbon_kinds(mol):
    """The kinds of carbon atoms as a list of lists of atom numbers from 0: the neighbours are compared until nothing changes."""
    near = defaultdict(list)
    for b in mol.bonds:
        near[b.a].append((b.order, b.b))
        near[b.b].append((b.order, b.a))
    say = {i: (a.symbol, a.h) for i, a in enumerate(mol.atoms)}
    for _ in mol.atoms:
        say = {i: hash((say[i], tuple(sorted((o, say[j]) for o, j in near[i])))) for i in say}
    out = defaultdict(list)
    for i, a in enumerate(mol.atoms):
        if a.symbol == "C":
            out[say[i]].append(i)
    return sorted(out.values())


for _n, _count in zip(NINE, (3, 2, 3, 3, 3, 3, 2, 2, 3), strict=True):
    assert len(carbon_kinds(molecules.structure(record(_n)))) == _count
for (_r, _), _count in zip(SEVEN, (4, 4, 3, 2, 4, 3, 2), strict=True):
    assert len(carbon_kinds(molecules.structure(record(_r)))) == _count


def words(c, x, y, text, colour="ink", pos="center", **kw):
    """One line of words on its baseline; a word that starts with $ is math."""
    c.text((x, y), text if text.startswith("$") else STRUT + text, color=colour, pos=pos, **kw)


def lines(c, x, y, texts, colour="ink", pos="center", step=0.42):
    """Lines of words, the first one at y."""
    for k, t in enumerate(texts):
        words(c, x, y - step * k, t, colour, pos)


def draw(c, name, x, y, bond=0.62, flip=False, **kw):
    """The skeletal formula of a record with the middle of its atoms at (x, y). flip shows it from behind. Gives the drawing with the places of the atoms."""
    import numpy as np
    mol = molecules.structure(record(name))
    if flip:
        mol = replace(mol, xy=[(-a, b) for a, b in mol.xy])
    xy = np.asarray(mol.xy, float)
    mid = (xy.min(axis=0) + xy.max(axis=0)) / 2
    return molecules.skeletal(c, mol, at=tuple(np.array([x, y]) + bond * (xy[0] - mid)), bond=bond, **kw)


def small(c, name, x, y, wide, **kw):
    """The skeletal formula with the middle of the whole drawing, letters too, at (x, y), and as large as the width allows."""
    for bond in (0.44, 0.42, 0.4, 0.38, 0.36, 0.34, 0.32, 0.3, 0.28, 0.26, 0.24):
        n = len(c.items)
        try:
            a, b, p, q = draw(c, name, x, y, bond, **kw).box
        except ValueError:
            break
        del c.items[n:]
        if p - a <= wide:
            return draw(c, name, 2 * x - (a + p) / 2, 2 * y - (b + q) / 2, bond, **kw)
    del c.items[n:]
    raise ValueError(f"{name} does not fit in {wide} cm")


__all__ = ["CARBON", "CLUES", "ENOL", "INFRARED", "KINDS", "LINES_A", "LINES_B", "MASS", "NAMES", "NINE", "PROTON", "RED", "SEVEN", "carbon_kinds",
           "draw", "lines", "record", "small", "words"]
