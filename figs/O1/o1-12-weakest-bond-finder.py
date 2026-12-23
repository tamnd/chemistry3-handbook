"""O1, Chapter 12, fig:rad-weakest-bond-finder. Five molecules with their weakest C-H bond and their weakest C-C bond."""

import numpy as np
from _o1_12 import KJ, WRONG, hydrogens, page, put, skeletal, tint, words

from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

H = 2.35
ROWS = [("ethane", 1, 0, (1,), "primary-H"), ("propane", 2, 0, (2,), "secondary-H"), ("2-methylpropane", 2, 0, (2,), "tertiary-H"),
        ("propene", 1, 0, (1,), "allylic-H"), ("toluene", 1, 0, (1,), "benzylic-H")]


@figure("o1-12-weakest-bond-finder", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Five molecules in a row with two numbers under each, in kilojoules per mole. Ethane: C-H 423, C-C 377. Propane: C-H 413, C-C 372. "
            "2-Methylpropane: C-H 404, C-C 371. Propene: C-H 372, C-C 424. Toluene: C-H 376, C-C 433. The hydrogens of the weakest C-H bond are "
            "marked in each molecule.")
def weakest_bond_finder(c):
    page(c, FULL, H)
    for k, (name, carbon, _, h, bond) in enumerate(ROWS):
        x = 2.25 + 2.35 * k
        size = 0.6 if k > 2 else 0.72
        trial = put(c.__class__(), lambda cc, p: skeletal(cc, name, p, bond=size, h=h), 0, 0)
        wide = trial.box[2] - trial.box[0]
        d = put(c, lambda cc, p: skeletal(cc, name, p, bond=size, h=h), x - wide / 2 - (0.12 if k == 3 else 0), 4.2)
        for i, _, _ in hydrogens(d):
            c.circle(d.at[i], 0.22, n=36, fill=tint(WRONG, 0.75), color=None, layer=FILL)
        words(c, x, 2.35, name)
        ch, cc_ = KJ[bond], KJ[name + " C-C"]
        for y, v, w in ((1.45, ch, cc_), (0.7, cc_, ch)):
            if v < w:
                c.rounded_rect(x - 0.45, y - 0.27, x + 0.45, y + 0.27, 0.08, fill=tint(WRONG, 0.82), color=WRONG, width=0.9)
            words(c, x, y, str(v))
    words(c, 0.2, 1.45, "C-H", pos="right")
    words(c, 0.2, 0.7, "C-C", pos="right")
    c.segment((0.2, 1.95), (13.1, 1.95), color="light", width=0.8)
