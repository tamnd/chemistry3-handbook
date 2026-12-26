"""F7, Chapter 3, fig:fbd-ten-hands. Ten molecules at rest, for the check."""

import numpy as np
from _f7_02 import allene, ce, only_centre, read
from _f7_03 import level, page, shown

from chb.figlib import FULL, figure

COLOURS = "real"


CELLS = [("CHBrClF", lambda: read("bromochlorofluoromethane"), (15, 14), 0.62), ("CH2Cl2", lambda: read("dichloromethane"), (30, 14), 0.62), ("alanine", lambda: level(read("alanine-l")), (20, 14), 0.4),
         ("H2O2", lambda: read("hydrogen-peroxide"), (25, 14), 0.75), ("allene", allene, (30, 14), 0.5),
         ("penta-2,3-diene", lambda: read("penta-2-3-diene"), (20, 24), 0.36), ("a dichloroethene", lambda: read("e-1-2-dichloroethene"), (0, 14), 0.5), ("cyclobutane", lambda: read("cyclobutane"), (25, 20), 0.55),
         ("tartaric acid", lambda: read("tartaric-acid-2r3r"), (20, 14), 0.36), ("CHFCl-CHFCl", lambda: level(only_centre()), (0, 14), 0.5)]


@figure("f7-03-check-ten-hands", size=(FULL, 2.9), kind="molecule-3d",
        alt="Ten small models with the numbers 1 to 10 and names: CHBrClF, CH2Cl2, alanine, hydrogen peroxide, allene, penta-2,3-diene, a dichloroethene with the chlorine atoms on opposite sides, cyclobutane with a bent ring, tartaric acid, and a chain CHFCl-CHFCl whose equal atoms lie opposite to each other.")
def ten(c):
    page(c, FULL, 2.9)
    for k, (words, model, way, scale) in enumerate(CELLS):
        x, y = 1.4 + 2.67 * (k % 5), 5.75 - 3.55 * (k // 5)
        mol, xyz = model()
        shown(c, (mol, xyz - np.mean([xyz.min(axis=0), xyz.max(axis=0)], axis=0)), (*way, scale, (x, y)))
        if words[0].isupper():
            c.label((x, y - 1.45), r"\text{-}".join(ce(w) for w in words.split("-")), pos="center")
        else:
            c.text((x, y - 1.45), words, size="small")
        c.text((x - 1.1, y + 1.2), str(k + 1), size="small", color="muted")
