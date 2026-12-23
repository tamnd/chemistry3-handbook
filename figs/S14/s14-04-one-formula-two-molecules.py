"""S14, Chapter 4, fig:shr-one-formula-two-molecules. Ethanol and dimethyl ether: the pairs above, the models below."""

import chb.figlib.molecules as mo
from _s14_04 import ETHANOL, ETHER, draw, page, words
from chb.figlib import WIDE, figure, models

TWO = [("ethanol", ETHANOL, mo.structure("structures/ethanol.yaml"), 2.55), ("dimethyl ether", ETHER, mo.structure("structures/dimethyl-ether.yaml"), 8.25)]
assert ETHANOL.brought == ETHER.brought == 20 and ETHANOL.shared == ETHER.shared == 8 and ETHANOL.pairs == ETHER.pairs == 2


@figure("s14-04-one-formula-two-molecules", size=(WIDE, 2.5), aspect="auto", kind="drawing",
        alt="Left ethanol: C, C and O in a row, and one H on the O. Right dimethyl ether: C, O and C in a row, and all H on carbon. "
            "Both have eight lines and two lone pairs on O. Below each drawing stands its model of balls and sticks.")
def two_molecules(c):
    page(c, WIDE, 2.5)
    for name, d, mol, x in TWO:
        draw(c, d, (x - 0.86, 4.7), bond=0.86)
        words(c, (x, 3.05), name)
        models.molecule(c, mol, turn=12, tilt=14, scale=0.62, at=(x, 1.35))
