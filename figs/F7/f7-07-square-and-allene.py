"""F7, Chapter 7, fig:apt-square-allene. Bromine pentafluoride and allene with their main axes, and one table of numbers for both."""

import numpy as np
from _f7 import axis
from _f7_02 import allene
from _f7_07 import ROWS, page, table

from chb.figlib import FULL, figure, models, molecules
from chb.molecule import solid


@figure("f7-07-square-and-allene", size=(FULL, 3.1), kind="molecule-3d",
        alt="At the left bromine pentafluoride, a pyramid on a square, with an upright axis and the filled square of a quarter turn. At the right allene with the open square of an improper quarter turn on its long axis. Under each stands its table, with 25 equal numbers. Only the classes in the head differ: two C4, two sigma v against two S4, two C2 prime.")
def both(c):
    page(c, FULL, 3.1)
    assert list(ROWS["C4v"].values()) == list(ROWS["D2d"].values())
    v = (24, 20, 0.62, (3.2, 5.75))
    mol = molecules.structure("structures/bromine-pentafluoride.yaml")
    up = np.asarray(solid(mol)[1], float) * (1, -1, -1)                                   # the single fluorine atom at the top
    models.molecule(c, mol, *v[:2], scale=v[2], at=v[3], xyz=up, more=axis(c, (0, 1, 0), 4, *v, half=2.4, clear=0.6))
    v = (30, 16, 0.62, (10.2, 5.75))
    mol, xyz = allene()
    models.molecule(c, mol, *v[:2], scale=v[2], at=v[3], xyz=xyz, more=axis(c, (0, 1, 0), 4, *v, half=2.45, improper=True, clear=0.3))
    for x, g in ((0.25, "C4v"), (7.25, "D2d")):
        table(c, x, 3.75, g, w=0.96, h=0.58, first=1.05, more=False)
