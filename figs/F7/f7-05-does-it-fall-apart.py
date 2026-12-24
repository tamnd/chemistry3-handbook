"""F7, Chapter 5, fig:mtx-cut. A line through the middle of ammonia, and the lines to which the six moves carry it."""

import math

import numpy as np
from _f7 import TURN, page
from _f7_05 import SIX, TWO, ammonia, polar

from chb.figlib import FULL, figure


def lines(deg):
    """The angles, from 0 to 180 degrees, of the lines to which the six moves carry the line at deg."""
    v = np.array([math.cos(math.radians(deg)), math.sin(math.radians(deg))])
    out = []
    for name in SIX:
        w = TWO[name] @ v
        a = math.degrees(math.atan2(w[1], w[0])) % 180
        if not any(min(abs(a - b), 180 - abs(a - b)) < 1e-3 for b in out):
            out.append(a)
    return out


@figure("f7-05-does-it-fall-apart", size=(FULL, 2.6), kind="drawing",
        alt="Ammonia from above twice, with a strong blue line through the nitrogen atom. On the left the line lies at 20 degrees, and the six moves carry it to five other lines, thin and broken: six lines in all. On the right it goes through a hydrogen atom, and the moves carry it to two other lines: three lines in all.")
def fall(c):
    page(c, FULL, 2.6)
    for x, deg, many in ((3.4, 20, 6), (10.0, 0, 3)):
        at, found = (x, 3.45), lines(deg)
        assert len(found) == many
        for a in found[1:]:
            c.segment(polar(2.5, a + 180, at), polar(2.5, a, at), color="muted", width=1.0, dash="dashed")
        c.segment(polar(2.6, deg + 180, at), polar(2.6, deg, at), color=TURN, width=2.2)
        ammonia(c, at, 1.25, 0, 0.25)
        c.text((x, 0.4), f"{many} lines", tick=True)
