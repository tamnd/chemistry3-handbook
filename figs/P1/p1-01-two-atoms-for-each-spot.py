"""P1, Chapter 1, fig:ato-two-atoms-for-each-spot. The area of one spot on graphite holds two atoms of carbon."""

import math

from _p1_01 import GRAIN, MARK

from chb.figlib import FULL, figure, tint

A = 0.249                                                 # nm, read from the picture
ROWS = A * math.sqrt(3) / 2
ONE = 12.011 / (2.23 * 0.602214076) / 1000 / 0.336 * 1.0  # nm2: the area of one atom, from the density and the layers
assert f"{ROWS:.3f}" == "0.216" and f"{A * ROWS:.4f}" == "0.0537" and f"{ONE:.4f}" == "0.0266"
assert f"{A * ROWS / ONE:.2f}" == "2.02"
U = 7.2                                                   # cm for one nm


@figure("p1-01-two-atoms-for-each-spot", size=(FULL, 2.7), panels=2, kind="crystal",
        alt="Left, the bright spots of the picture as orange discs in rows. A slanted box joins four of them: 0.249 "
            "nanometres wide and 0.216 high. Right, the net of carbon atoms in the same place. In the same box lie one "
            "bright atom and one dark one.")
def two_atoms(a, b):
    def spot(i, j):
        return (U * A * (i + 0.5 * j), U * ROWS * j)

    for c in (a, b):
        c.view(-2.2, 4.8, -2.05, 3.7)
    cells = [(i, j) for j in range(-1, 3) for i in range(-3, 4) if -1.9 < spot(i, j)[0] < 4.6]
    for i, j in cells:
        a.circle(spot(i, j), 0.27, fill=tint(GRAIN, 0.45), color=None)
        b.circle(spot(i, j), 0.27, fill=tint(GRAIN, 0.7), color=None)
    lift = U * A / math.sqrt(3)
    for i, j in cells:
        x, y = spot(i, j)
        for p in ((x, y - lift), (x + U * A / 2, y + lift / 2), (x - U * A / 2, y + lift / 2)):
            b.segment((x, y), p, width=0.9)
            b.circle(p, 0.13, fill="white", color="ink", width=0.9)
    for i, j in cells:
        b.circle(spot(i, j), 0.13, fill="ink", color=None)
    # the box has its middle between a bright atom and the dark one below it
    e, f, y0 = U * A / 2, U * A / 4, -lift / 2
    h = U * ROWS / 2
    for c in (a, b):
        c.path([(-e - f, y0 - h), (e - f, y0 - h), (e + f, y0 + h), (-e + f, y0 + h)], closed=True, color=MARK, width=1.6)
    a.text((f, y0 + h + 0.3), "0.249 nm", color=MARK)
    a.arrow((e + f + 0.2, y0 - h), (e + f + 0.2, y0 + h), color=MARK, width=0.9, both=True)
    a.text((e + f + 0.3, y0 + 0.02), "0.216 nm", pos="right", color=MARK, halo=True)
    a.caption = "one box, one bright spot"
    b.caption = "one box, two atoms"
