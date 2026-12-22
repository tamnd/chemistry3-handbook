"""F4, Chapter 4, fig:cpx-six-teeth. The ion [Co(edta)]- from the crystal of its potassium salt, entry 1551607 of the
Crystallography Open Database, with the places of its atoms in angstroms from cobalt. The hydrogens are left out."""

import math

from _f4_models import model
from _f4_tags import MARK, STRUT, page

from chb.figlib import WIDE, figure

ATOMS = {"Co1": (0.0, 0.0, 0.0), "N1": (-0.897, 0.971, 1.408), "C1": (-2.282, 1.224, 0.88), "C2": (-2.142, 1.609, -0.575),
         "N2": (-1.377, 0.507, -1.243), "C3": (-0.8, 0.097, 2.603), "C4": (0.579, -0.54, 2.588), "O1": (1.171, -0.559, 1.446),
         "O2": (1.049, -1.007, 3.625), "C5": (-0.157, 2.258, 1.639), "C6": (0.959, 2.451, 0.654), "O3": (1.037, 1.564, -0.282),
         "O4": (1.724, 3.409, 0.764), "C7": (-2.237, -0.695, -1.511), "C8": (-1.987, -1.794, -0.502), "O5": (-0.977, -1.588, 0.302),
         "O6": (-2.677, -2.8, -0.493), "C9": (-0.656, 0.893, -2.481), "C10": (0.5, -0.101, -2.641), "O7": (0.848, -0.736, -1.561),
         "O8": (1.026, -0.29, -3.743)}
TEETH = ("N1", "N2", "O1", "O3", "O5", "O7")
TURN, TILT = 60, 80


@figure("f4-04-six-teeth", size=(WIDE, 2.75), aspect="auto", kind="molecule-3d",
        alt="A model of balls and sticks. Cobalt is in the middle. Two nitrogens and four oxygens hold it with wide sticks, at the "
            "six places of an octahedron. Chains of carbon join these six atoms, so that one molecule is wrapped round the metal.")
def six_teeth(c):
    page(c, WIDE, 2.75)
    names = list(ATOMS)
    xyz = list(ATOMS.values())
    bonds = [(i, j) for i in range(len(names)) for j in range(i + 1, len(names))
             if math.dist(xyz[i], xyz[j]) < (2.2 if i == 0 else 1.7)]
    held = [(0, j) for i, j in bonds if i == 0]
    assert sorted(names[j] for _, j in held) == sorted(TEETH) and len(bonds) == 25
    model(c, [n.rstrip("0123456789") for n in names], xyz, bonds, turn=TURN, tilt=TILT, scale=0.98, at=(WIDE * 1.27, 3.75),
          bold=held, balls=0.82, least=0.15)
    c.text((WIDE * 1.27, 0.2), STRUT + "six wide sticks, one ligand", color=MARK)
