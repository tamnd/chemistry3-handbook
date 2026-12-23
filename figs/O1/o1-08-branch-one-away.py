"""O1, Chapter 8, fig:sub-one-away. Three bromides along the bond from the carbon atom with bromine to the next one."""

import numpy as np
from _o1_08 import IN, WRONG, arrow, page, words

from chb.figlib import FULL, figure, molecules

THREE = [("1-bromopropane", "one branch"), ("1-bromo-2-methylpropane", "two branches"), ("1-bromo-2-2-dimethylpropane", "three branches")]


@figure("o1-08-branch-one-away", size=(FULL, 2.1), kind="structure",
        alt="Three views along a carbon-carbon bond, with bromine at the top of the front atom and a blue arrow of the nucleophile from below. In the first and the "
            "second view a hydrogen atom of the back carbon points down to the arrow. In the third view a CH3 group points down and stands in the way.")
def branch_one_away(c):
    page(c, FULL, 2.1)
    for x, (name, say) in zip((2.25, 6.73, 11.2), THREE, strict=True):
        mol = molecules.structure(f"structures/{name}.yaml")
        bromine = next(i for i, a in enumerate(mol.atoms) if a.symbol == "Br")
        first = mol._near(bromine)[0]
        second = next(j for j in mol._near(first) if j != bromine)
        methyls = [j for j in mol._near(second) if j != first]
        free = len(methyls) < 3
        molecules.newman(c, mol, bond=(first + 1, second + 1), torsion=(bromine + 1, 0 if free else methyls[0] + 1), angle=180, at=(x, 3.75), r=0.62)
        arrow(c, np.array([x, 1.25]), np.array([x, 1.95]), IN if free else WRONG, 1.6)
        if not free:
            for d in (0.16, -0.16):
                c.segment((x - 0.16, 1.6 - d), (x + 0.16, 1.6 + d), color=WRONG, width=1.4)
        words(c, x, 0.9, r"$\mathrm{Nu}$", IN)
        words(c, x, 0.3, say)
