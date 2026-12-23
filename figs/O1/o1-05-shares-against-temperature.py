"""O1, Chapter 5, fig:trn-temperature. The share of anti butane, and of the two gauche forms together, from 100 K to 1000 K."""

import numpy as np
from _o1_05 import CENTRE, DEAR, GAUCHE, R, page, ph

from chb.figlib import WIDE, figure

H = 2.5


def anti(kelvin):
    return 100 / (1 + 2 * np.exp(-GAUCHE / (R * kelvin)))


HALF = GAUCHE / (R * np.log(2))
assert [round(float(anti(t)), 1) for t in (200, 298.15, 400, 1000)] == [83.1, 69.8, 61.1, 44.1] and round(HALF) == 659


@figure("o1-05-shares-against-temperature", size=(WIDE, H), aspect="auto", kind="graph",
        alt="Two curves of a share in percent against the temperature from 100 to 1000 kelvin. The share of the anti form falls from "
            "98 percent to 44 percent and comes near a dashed line at one third. The share of the two gauche forms together rises. "
            "The curves cross at 659 kelvin. A mark at 298 kelvin shows 70 percent anti.")
def shares_temperature(c):
    page(c, WIDE, H)
    f = ph.Frame(c, (100, 1000), (0, 100), box=(1.5, 1.35, 9.9, 5.4))
    f.axes("", "", xticks=(100, 298, 500, 659, 800, 1000), yticks=(0, 25, 50, 75, 100), over=0.0)
    c.text(f(100, 100) + (0.5, 0.45), "share in percent")
    c.text((5.7, 0.5), "temperature in kelvin")
    c.path([f(100, 100 / 3), f(1000, 100 / 3)], color="muted", width=0.9, dash="dashed")
    f.curve(anti, color=CENTRE)
    f.curve(lambda t: 100 - anti(t), color=DEAR)
    c.point(f(298.15, anti(298.15)), color=CENTRE, r=3)
    c.text(f(298, 70) + (0.55, 0.3), "70")
    c.text(f(180, 86) + (0.95, 0.35), "anti", color=CENTRE)
    c.text(f(800, 64), "two gauche forms", color=DEAR)
    c.text(f(880, 100 / 3) + (0, -0.3), "one third")
