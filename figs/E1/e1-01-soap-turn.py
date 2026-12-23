"""E1, Chapter 1, fig:soa-soap-turn. The stearate ion as balls and sticks, from the side and from its head. Turns on the web."""

import numpy as np
from _e1 import page
from _e1_01 import STRUT

from chb.figlib import FULL, figure
from chb.figlib import models
from chb.figlib import molecules as mo

STEARATE = mo.structure("structures/octadecanoate.yaml")
SCALE, TURN = 0.4, -66


@figure("e1-01-soap-turn", size=(FULL, 1.75), kind="molecule-3d",
        alt="The soap ion as balls and sticks. From the side: a long zigzag of dark carbon atoms with white hydrogen atoms on both sides, and two red "
            "oxygen atoms at the right end. From the head: the two oxygen atoms in front, and the tail behind them as a small bundle.")
def soap_turn(c):
    page(c, FULL, 1.75)
    models.molecule(c, STEARATE, turn=0, tilt=25, scale=SCALE, at=(4.9, 2.6))
    places = np.asarray(models.mo.solid(STEARATE)[1], float)
    head = places[:, 0].max()                          # the eye looks at the head, and the tail goes away behind it
    models.molecule(c, STEARATE, turn=TURN, tilt=14, scale=0.42, at=(12.0, 2.2), xyz=places - [head, 0, 0])
    c.text((4.9, 0.75), STRUT + "from the side")
    c.text((11.6, 0.75), STRUT + "from the head")
