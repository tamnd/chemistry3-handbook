"""E1, Chapter 2, fig:hai-turn. The ion of behentrimonium chloride as balls and sticks, from the side and from its head. Turns on the web."""

import numpy as np
from _e1 import page
from _e1_02 import STRUT

from chb.figlib import FULL, figure
from chb.figlib import models
from chb.figlib import molecules as mo

ION = mo.structure("structures/docosyltrimethylazanium.yaml")


@figure("e1-02-conditioner-turn", size=(FULL, 1.75), kind="molecule-3d",
        alt="The ion as balls and sticks. From the side: a long zigzag of 22 dark carbon atoms with white hydrogen atoms, and at the right end a blue nitrogen "
            "atom with three more carbon atoms. From the head: the nitrogen with three groups in front, and the tail behind them.")
def conditioner_turn(c):
    page(c, FULL, 1.75)
    places = np.asarray(models.mo.solid(ION)[1], float)
    n = next(i for i, a in enumerate(ION.atoms) if "N" in str(a).split("'"))
    far = 1 if places[n, 0] > places[:, 0].mean() else -1
    places = places * [far, far, 1]                     # the head to the right: a half turn about the third axis
    models.molecule(c, ION, turn=0, tilt=25, scale=0.32, at=(4.95, 2.6), xyz=places - places.mean(0))
    models.molecule(c, ION, turn=-66, tilt=14, scale=0.42, at=(12.0, 2.3), xyz=places - places[n])
    c.text((4.95, 0.75), STRUT + "from the side")
    c.text((11.8, 0.75), STRUT + "from the head")
