"""P1, Chapter 3, fig:lim-aspirin. Salicylic acid and aspirin, laid on each other by their rings. The still twin of
interactive/aspirin-turn."""

import numpy as np

from chb import molecule as mole
from chb.figlib import BACK, FULL, figure, models, molecules
from chb.figlib import chem as ch

ACID = molecules.structure("structures/salicylic-acid.yaml")
ASPIRIN = molecules.structure("structures/aspirin.yaml")
SAME = ((3, 9), (4, 8), (5, 7), (6, 6), (7, 5), (8, 4), (9, 3))        # atoms of the ring and its oxygen, acid and aspirin
NEW = (0, 1, 2, 13, 14, 15)                                             # the atoms that came from the other reactant
TURN, TILT = -35, -10
SCALE = 0.62
assert dict(ch.atoms_of("C9H8O4")) == {"C": 9, "H": 8, "O": 4}


def laid():
    """The places of the atoms of aspirin, turned so that its ring lies on the ring of salicylic acid."""
    p, q = (np.asarray(mole.solid(m)[1], float) for m in (ASPIRIN, ACID))
    a, b = np.array([p[j] for _, j in SAME]), np.array([q[i] for i, _ in SAME])
    u, _, vt = np.linalg.svd((a - a.mean(0)).T @ (b - b.mean(0)))
    d = np.diag([1, 1, np.sign(np.linalg.det(u @ vt))])
    r = u @ d @ vt
    assert np.abs((a - a.mean(0)) @ r + b.mean(0) - b).max() < 0.2
    return (p - a.mean(0)) @ r + b.mean(0)


def patch(c, places, atoms):
    """A yellow patch behind some atoms. A hydrogen atom gets the smaller one."""
    for i in atoms:
        q = models.view(np.asarray(places[i], float), TURN, TILT)
        f = SCALE * models.EYE / (models.EYE - q[2])
        c.circle((f * q[0], f * q[1]), SCALE * (0.75 if i < 13 else 0.55), color=None, fill="#FCE9A7", layer=BACK)


@figure("p1-03-aspirin-3d", size=(FULL, 2.3), panels=2, kind="molecule-3d",
        alt="Two molecules as balls and sticks. Salicylic acid has a ring of six carbon atoms with two groups side by side. "
            "One hydrogen atom of the second group is on a yellow patch. Aspirin has the same ring and the same first "
            "group. In the place of that hydrogen atom sits a new part with two carbon atoms, one oxygen atom and three "
            "hydrogen atoms, on a yellow patch.")
def aspirin(a, b):
    places = laid()
    patch(a, mole.solid(ACID)[1], (15,))
    models.molecule(a, ACID, turn=TURN, tilt=TILT, scale=SCALE)
    patch(b, places, NEW)
    models.molecule(b, ASPIRIN, turn=TURN, tilt=TILT, scale=SCALE, xyz=places)
    a.caption = "salicylic acid, $\\mathrm{C_7H_6O_3}$"
    b.caption = "aspirin, $\\mathrm{C_9H_8O_4}$"
