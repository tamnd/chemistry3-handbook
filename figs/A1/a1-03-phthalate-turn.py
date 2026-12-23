"""A1, Chapter 3, fig:std-turn. The hydrogen phthalate ion from three sides. The acid proton has its letter beside it."""

import numpy as np
from _a1_03 import SALT, STRUT, page

from chb import molecule as mo
from chb.figlib import FULL, figure, models, molecules

MOL = molecules.structure("structures/hydrogen-phthalate.yaml")
ACID = 12                                # the number of the acid proton in the record
SIDES = ((3.15, 0, 0, "from the front"), (7.5, 60, 15, "turned by 60 degrees"), (11.4, 90, 0, "from the side"))


@figure("a1-03-phthalate-turn", size=(FULL, 2.2), aspect="auto", kind="particles",
        alt="The ion as balls and sticks from three sides: a flat ring of six carbon atoms with two groups of one carbon and two oxygen atoms. One group has a proton, marked "
            "with a letter H. From the side one sees that both groups are turned out of the plane of the ring.")
def turn(c):
    page(c, FULL, 2.2)
    full, places = mo.solid(MOL)
    near = [b for b in full.bonds if ACID in (b.a, b.b)]
    assert full.atoms[ACID].symbol == "H" and len(near) == 1 and {full.atoms[near[0].a].symbol, full.atoms[near[0].b].symbol} == {"H", "O"}
    k = 0.72
    for x, a, b, words in SIDES:
        models.molecule(c, MOL, turn=a, tilt=b, scale=k, at=(x, 3.05))
        q = models.view(places[ACID], a, b)
        z = models.EYE / (models.EYE - q[2])
        p = np.array([x + k * z * q[0], 3.05 + k * z * q[1]])
        c.circle(p, 0.3, n=40, color=SALT, width=1.5)
        c.text((p[0] - 0.32 if x < 9 else p[0] + 0.32, p[1] + 0.1), STRUT + "\\textbf{H}", pos="left" if x < 9 else "right", color=SALT)
        c.text((x, 0.35), STRUT + words, color="mutedtext")
