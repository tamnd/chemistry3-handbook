"""O1, Chapter 5, fig:trn-ethane-curve. The energy of ethane against the turn angle, for one whole turn."""

import numpy as np
from _o1_05 import COLD, DEAR, ETHANE, SHAPE, circle, measured, page, three_hills, turn_axes

from chb.figlib import WIDE, figure

COLOURS = "real"
H = 2.6
TOP = SHAPE["ethane eclipsed"]
x, y = measured("ethane")
assert abs(y.max() - 12.25) < 0.02 and TOP == 12.5


@figure("o1-05-ethane-curve", size=(WIDE, H), aspect="auto", kind="energy-profile",
        alt="A curve of energy against the turn angle of ethane, from 0 to 360 degrees. It has three equal hills of about 12.5 "
            "kilojoules per mole at 0, 120 and 240 degrees and three valleys of zero at 60, 180 and 300 degrees. Points of the "
            "curve fitted to measurements lie on it. A circle with hidden hydrogen atoms stands over a hill and one with free hydrogen "
            "atoms over a valley.")
def ethane_curve(c):
    page(c, WIDE, H)
    f = turn_axes(c, (1.25, 1.35, 10.2, 4.3), 15, (0, 5, 10, 15))
    f.curve(three_hills(TOP), color=COLD)
    turn = np.concatenate([x, 120 + x, 240 + x])
    for a, e in zip(turn, np.tile(y, 3), strict=True):
        if a % 15 < 0.1 and a < 361:
            c.circle(f(a, e), 0.055, color="ink", fill="white", width=0.8)
    circle(c, (f(120, 0)[0], 5.6), *ETHANE, 0, r=0.3, reach=0.66, back_color=DEAR)
    circle(c, (f(300, 0)[0], 5.6), *ETHANE, 60, r=0.3, reach=0.66)
    for a, top in ((120, TOP), (300, 0)):
        c.path([(f(a, 0)[0], 4.75), f(a, top + 0.7)], color="muted", width=0.7, dash="dotted")
