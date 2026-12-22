"""P1, Chapter 11, fig:sha-both-halves. CH4, CCl4 and CHCl3: no lone pair in the middle, and one of them is polar."""

import numpy as np

from chb.figlib import FULL, domains, figure, molecules

CH4 = molecules.structure("structures/methane.yaml")
CCL4 = molecules.structure("structures/tetrachloromethane.yaml")
CHCL3 = molecules.structure("structures/trichloromethane.yaml")


def bonds(mol):
    """An arrow for each bond, from the negative to the positive end, with a guess for its size: C-H small, C-Cl large."""
    atoms = domains.models.mo.solid(mol)[0]
    centre = next(i for i in range(1, 6) if atoms.atoms[i - 1].symbol == "C")
    out = {}
    for j in atoms.neighbours(centre):
        if atoms.atoms[j - 1].symbol == "H":
            out[(centre, j)] = 0.5
        else:
            out[(j, centre)] = 1.3
    return out


for _mol, _zero in ((CH4, True), (CCL4, True), (CHCL3, False)):
    assert (np.linalg.norm(domains.dipole(_mol, bonds(_mol))) < 0.02) == _zero


@figure("p1-11-both-halves", size=(FULL, 2.2), panels=3, share=False, kind="molecule-3d",
        alt="Three tetrahedral molecules without a lone pair on the carbon, with an arrow at each bond. In methane four short "
            "arrows cancel, in tetrachloromethane four long arrows cancel. In trichloromethane three long arrows and one short "
            "arrow all point toward the side of the hydrogen, and the molecule has 1.01 debye.")
def both_halves(*panels):
    for c, mol, name, words in zip(panels, (CH4, CCL4, CHCL3), ("methane", "tetrachloromethane", "trichloromethane"),
                                   ("four equal arrows, 0 D", "four equal arrows, 0 D", "one is different, 1.01 D"), strict=True):
        domains.molecule(c, mol, turn=20, tilt=8, scale=0.72, lobes=(), arrows=bonds(mol), debye=0.8, gap=0.42)
        c.text((0, -1.75), words, pos="center", color="accent")
        c.caption = name
