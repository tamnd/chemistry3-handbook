"""P2, Chapter 1, fig:eqp-citric-acid-3d. A molecule of citric acid, with the three hydrogen atoms that it can give away."""

import os

import numpy as np

from chb.figlib import WIDE, figure
from chb.figlib import models, molecules

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
ACID = molecules.structure(os.path.join(ROOT, "structures", "citric-acid.yaml"))
ALT = ("One molecule of citric acid as balls and sticks: 6 carbon, 7 oxygen and 8 hydrogen atoms. Three hydrogen atoms, "
       "each at the end of an acid group COOH, have a ring and the numbers 1, 2 and 3.")
GIVES = [13, 17, 20]           # the hydrogen atoms of the three COOH groups, in the order of the record
TURN, TILT, SCALE = -25, -10, 0.82


@figure("p2-01-citric-acid-3d", size=(WIDE, 2.7), alt=ALT, kind="molecule-3d")
def citric_acid_3d(c):
    full, places = models.mo.solid(ACID)
    symbols = [a.symbol for a in full.atoms]
    assert [symbols.count(e) for e in "CHO"] == [6, 8, 7]
    near = {i: next(b.other(i) for b in full.bonds if i in (b.a, b.b)) for i in GIVES}
    for o in near.values():    # each of them sits on an oxygen whose carbon has a second oxygen with a double bond
        carbon = next(b.other(o) for b in full.bonds if o in (b.a, b.b) and symbols[b.other(o)] == "C")
        assert any(b.order == 2 for b in full.bonds if carbon in (b.a, b.b))
    models.molecule(c, ACID, turn=TURN, tilt=TILT, scale=SCALE)
    middle = SCALE * models.view(np.mean(places, axis=0), TURN, TILT)[:2]
    for n, i in enumerate(GIVES, 1):
        q = models.view(places[i], TURN, TILT)
        p = SCALE * models.EYE / (models.EYE - q[2]) * q[:2]
        out = (p - middle) / np.linalg.norm(p - middle)
        c.circle(p, 0.36, color="accent", width=1.4)
        c.text(p + 0.66 * out, str(n), color="accent")
