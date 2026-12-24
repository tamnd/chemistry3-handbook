"""F7, Chapter 5, fig:mtx-any-angle. Ammonia from above, turned by 40 and by 120 degrees, with the four numbers."""

import math

import numpy as np
from _f7 import RIGHT, TURN, WRONG, around, page
from _f7_05 import ammonia, cross, hook, matrix, polar

from chb.figlib import FULL, figure


@figure("f7-05-turn-any-angle", size=(FULL, 2.3), kind="drawing",
        alt="Two pictures of ammonia from above, with broken rings at the old places of the hydrogen atoms. Turned by 40 degrees, the atoms stand between the rings: a red cross. The numbers are 0.77, minus 0.64, 0.64, 0.77. Turned by 120 degrees, the atoms fill the rings: a green hook. The numbers are minus one half, minus root three over two, root three over two, minus one half.")
def angle(c):
    page(c, FULL, 2.3)
    for x, deg in ((2.1, 40), (8.65, 120)):
        at = (x, 2.9)
        fits = abs(deg % 120) < 1e-9
        for a in (0, 120, 240):
            c.circle(polar(1.45, a, at), 0.4, color="muted", width=0.9, dash="dashed")
        ammonia(c, at, 1.45, deg, 0.26)
        around(c, at, 2.05, 2, deg - 4, TURN)
        c.label(polar(2.42, deg / 2, at), rf"{deg}^\circ", pos="center", size="small", color=TURN)
        (hook if fits else cross)(c, (x - 1.75, 5.15), 0.2)
        a = math.radians(deg)
        matrix(c, (x + 3.55, 1.7), np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]]), cell=(0.92, 0.8), heads=("x", "y"))
    assert RIGHT != WRONG
