"""A1, Chapter 4, fig:spc-citrate-turn. Citric acid in space from two sides, with patches on the three protons that can leave. The
still twin of interactive/citrate-turn."""

import numpy as np
from _a1_04 import ANALYTE, tint

from chb import molecule as mole
from chb.figlib import BACK, FULL, figure, models, molecules

MOL = molecules.structure("structures/citric-acid.yaml")
LEAVE = (13, 17, 20)                      # the hydrogen atoms of the three acid groups
SCALE = 0.62
VIEWS = ((-20, 15), (70, 15))


def patch(c, places, turn, tilt):
    for i in LEAVE:
        q = models.view(np.asarray(places[i], float), turn, tilt)
        f = SCALE * models.EYE / (models.EYE - q[2])
        c.circle((f * q[0], f * q[1]), SCALE * 0.62, color=ANALYTE, width=0.8, fill=tint(ANALYTE, 0.7), layer=BACK)


full, PLACES = mole.solid(MOL)
assert [full.atoms[i].symbol for i in LEAVE] == ["H"] * 3
for i in LEAVE:                           # each sits on an oxygen atom whose carbon atom has a double-bonded oxygen atom
    o = next(b.a if b.b == i else b.b for b in full.bonds if i in (b.a, b.b))
    ca = next(b.a if b.b == o else b.b for b in full.bonds if o in (b.a, b.b) and i not in (b.a, b.b))
    assert any(b.order == 2 for b in full.bonds if ca in (b.a, b.b))


@figure("a1-04-citrate-turn", size=(FULL, 2.6), panels=2, kind="molecule-3d",
        alt="Citric acid as balls and sticks, from the front and turned by 90 degrees. Three hydrogen atoms, one in each acid group, are on blue patches. The fourth "
            "OH group, in the middle of the molecule, has no patch.")
def citrate(a, b):
    for c, (turn, tilt), words in zip((a, b), VIEWS, ("from the front", "turned by 90 degrees"), strict=True):
        patch(c, PLACES, turn, tilt)
        models.molecule(c, MOL, turn=turn, tilt=tilt, scale=SCALE)
        c.caption = words
