"""A1, Chapter 12, fig:elc-ring. The ring 18-crown-6 with a potassium ion in it, from above and from the side. The still twin of
interactive/ring-for-potassium. The potassium ion lies at the origin of the places, as the source has it."""

import numpy as np
from _a1_12 import STRUT, TITRANT, tint

from chb import molecule as mole
from chb.figlib import FULL, figure, models, molecules

MOL = molecules.structure("structures/18-crown-6.yaml")
FULLMOL, PLACES = mole.solid(MOL)
RINGS = [i for i, a in enumerate(FULLMOL.atoms) if a.symbol == "O"]
FAR = sorted({f"{np.linalg.norm(PLACES[i]):.2f}" for i in RINGS})
assert len(RINGS) == 6 and FAR == ["2.78", "2.79", "2.81"]
CENTRE = np.mean([PLACES[i] for i in range(len(FULLMOL.atoms))], axis=0)
SCALE = 0.56


@figure("a1-12-ring-for-potassium", size=(FULL, 2.9), panels=2, kind="molecule-3d",
        alt="A ring of twelve carbon and six oxygen atoms as balls and sticks, from above and from the side. A large orange ball with a plus, the potassium ion, sits in the middle. From above, six dashed "
            "lines go from it to the red oxygen atoms. From the side the ring is nearly flat, and the ion lies in its plane.")
def ring_for(a, b):
    for c, (turn, tilt), words in ((a, (0, 0), "from above"), (b, (0, 78), "from the side")):
        eye = lambda p, turn=turn, tilt=tilt: models.view(np.asarray(p, float) - CENTRE, turn, tilt)
        k = eye((0, 0, 0))
        f = SCALE * models.EYE / (models.EYE - k[2])
        for i in RINGS:
            q = eye(PLACES[i])
            g = SCALE * models.EYE / (models.EYE - q[2])
            c.path([(f * k[0], f * k[1]), (g * q[0], g * q[1])], color=TITRANT, width=0.9, dash="dashed")
        c.circle((f * k[0], f * k[1]), SCALE * 1.0, n=48, color=TITRANT, width=1.0, fill=tint(TITRANT, 0.55))
        c.text((f * k[0], f * k[1]), STRUT + "$\\mathrm{K^+}$")
        models.molecule(c, MOL, turn=turn, tilt=tilt, scale=SCALE)
        c.caption = words
