"""S14, Chapter 7, fig:rng-crystal-of-1928. Hexamethylbenzene: a ring with six arms, and three such plates on each other."""

import math

from _s14 import page
from _s14_06 import built
from _s14_07 import FLAT, arms, ring

from chb.figlib import FULL, figure

OUT = [((1.397 + 1.51) * math.sin(math.radians(60 * k)), 0.0, (1.397 + 1.51) * math.cos(math.radians(60 * k))) for k in range(6)]
BONDS = [(k, (k + 1) % 6, 1) for k in range(6)] + [(k, k + 6, 1) for k in range(6)]


@figure("s14-07-crystal-of-1928", size=(FULL, 2.35), kind="molecule-3d",
        alt="Left, a ring of six with a circle in it and the group CH3 at each of its six corners. Right, three such molecules without their hydrogen "
            "atoms, twelve carbon atoms each. They are flat and lie on each other like plates.")
def crystal(c):
    page(c, FULL, 2.35)
    p = ring(c, (3.2, 3.2), 1.05, circle=True)
    arms(c, p, (3.2, 3.2), {1: "CH_3", 2: "CH_3", 3: "CH_3", 4: "CH_3", 5: "CH_3", 6: "CH_3"}, long=0.5)
    c.label((3.2, 0.45), r"\mathrm{C_6(CH_3)_6}", pos="center")
    for k in range(3):
        built(c, [("C", q) for q in FLAT + OUT], BONDS, turn=12, tilt=22, scale=0.62, at=(9.7, 1.75 + 1.5 * k), k=0.8)
    c.text((9.7, 0.45), "three plates, H left out", size="small")
