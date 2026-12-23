"""O1, Chapter 1, fig:car-one-two-three. Ethane, ethene and ethyne to one scale, with the measured distance of the two carbons."""

import numpy as np
from _o1_01 import CENTRE, STRUT, centred, page, read

from chb.figlib import FULL, figure, molecules

THREE = (("ethane", 153.6, 2.15), ("ethene", 133.9, 6.5), ("ethyne", 120.3, 11.1))      # pm


@figure("o1-01-one-two-three-bonds", size=(FULL, 1.75), aspect="auto", kind="structure",
        alt="Ethane with one line between the two carbon atoms, 153.6 pm. Ethene with two lines, 133.9 pm. Ethyne with three lines, 120.3 pm. "
            "The places left on each carbon are three, two and one.")
def three_bonds(c):
    page(c, FULL, 1.75)
    for k, (name, pm, x) in enumerate(THREE):
        mol = read(name)
        assert mol.bonds[0].order == k + 1 and mol.atoms[0].h == 3 - k
        if k == 2:                                    # the four atoms of ethyne stand in one line
            for s in (-1, 1):
                c.text((x + 0.45 * s, 2.75), "C")
                c.text((x + 1.35 * s, 2.75), "H")
                c.segment((x + 0.64 * s, 2.75), (x + 1.16 * s, 2.75), width=1.0)
            for e in (-0.08, 0, 0.08):
                c.segment((x - 0.26, 2.75 + e), (x + 0.26, 2.75 + e), width=1.0)
            m = np.array([x, 2.75])
        else:
            d = centred(c, (x, 2.75), lambda cc, at, mol=mol: molecules.lewis(cc, mol, at, 0.9))
            m = (d.atom(1) + d.atom(2)) / 2
        long = pm / 160
        y = 1.32
        c.arrow((m[0] - long / 2, y), (m[0] + long / 2, y), color=CENTRE, width=1.0, both=True)
        c.text((m[0], 0.9), STRUT + f"{pm} pm", color=CENTRE)
        c.text((x, 0.35), STRUT + name + ("", ", 2 places on each C", ", 1 place")[k] if k else STRUT + "ethane, 3 places on each C")
