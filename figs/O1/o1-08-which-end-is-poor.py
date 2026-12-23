"""O1, Chapter 8, fig:sub-poor-end. Chloromethane with a map of its charge. One charge at chlorine gives the measured dipole moment."""

import numpy as np
from _o1_08 import IN, OUT, WRONG, arrow, carry, page, words
from _o1_charge import chargemap, strip

from chb import molecule as mo
from chb.figlib import FULL, figure, molecules

DEBYE = 4.80320                    # the dipole moment of one elementary charge at one angstrom, in debye
Q = 0.19
MOL = molecules.structure("structures/chloromethane.yaml")
FULL_MOL, PLACES = mo.solid(MOL)
CL = next(i for i, a in enumerate(FULL_MOL.atoms) if a.symbol == "Cl")
CHARGES = {i + 1: (-Q if i == CL else Q / 4) for i in range(5)}
MOMENT = DEBYE * np.linalg.norm(sum(q * np.array(PLACES[n - 1]) for n, q in CHARGES.items()))
assert abs(MOMENT - 1.87) < 0.02, MOMENT


@figure("o1-08-which-end-is-poor", size=(FULL, 2.5), kind="drawing",
        alt="A model of chloromethane with its skin coloured by charge. The end with chlorine, on the right, is red with a minus sign. The end with "
            "carbon and the hydrogen atoms, on the left, is blue with a plus sign. A negative ion on the left has an arrow toward the "
            "molecule, and a negative ion on the right has an arrow away from it.")
def poor_end(c):
    page(c, FULL, 2.5)
    c_atom = next(i for i, x in enumerate(FULL_MOL.atoms) if x.symbol == "C")
    xyz = carry(MOL, c_atom + 1, CL + 1, (1.0, 0.0, 0.0), roll=next(i for i, x in enumerate(FULL_MOL.atoms) if x.symbol == "H") + 1)[1]
    spots = chargemap(c, MOL, CHARGES, at=(6.73, 3.65), turn=-14, tilt=10, scale=0.8, signs=[(CL + 1, "-")], xyz=xyz)
    assert spots[CL][0] > 6.73
    c.segment((5.0, 3.65), (5.24, 3.65), color="ink", width=1.3)
    c.segment((5.12, 3.53), (5.12, 3.77), color="ink", width=1.3)
    for x, s, colour, lines in ((1.1, 1, IN, ("pulled in",)), (12.3, 0, WRONG, ("pushed away",))):
        c.circle((x, 3.65), 0.42, fill="white", color=colour, width=1.4)
        c.segment((x - 0.16, 3.65), (x + 0.16, 3.65), color=colour, width=1.6)
        if s:
            arrow(c, (x + 0.6, 3.65), (x + 2.2, 3.65), colour, 1.5)
        else:
            c.path([(x - 0.6, 3.65), (x + 0.0, 3.65)], color="white", width=0.1)
            arrow(c, (x - 0.75, 4.45), (x + 0.75, 4.45), colour, 1.5)
        words(c, x + (0.55 if s else 0), 2.75, lines[0], colour)
    words(c, 6.73, 5.95, "chloromethane")
    words(c, spots[CL][0] + 0.2, 1.5, r"$\mathrm{Cl}$", OUT)
    words(c, 5.75, 1.5, r"$\mathrm{CH_3}$")
    strip(c, 4.73, 0.4, 4.0)
