"""F7, Chapter 9, fig:see-at-rest. The dipole arrow of carbon dioxide at three moments of its three patterns."""

import numpy as np
from _f7 import page
from _f7_08 import ball_and_stick
from _f7_09 import AGAINST, BEND, DIPOLE, LINE, STICKS, TOGETHER, pull

from chb.figlib import FULL, figure

STEP, LONG = 0.27, 1.25                                                             # the step of the atoms, and cm of the arrow for a dipole moment of 1


def dipole(places):
    """The sum of charge times place, with +2 on carbon and -1 on each oxygen atom."""
    p = np.asarray(places, float)
    return 2 * p[0] - p[1] - p[2]


@figure("f7-09-at-rest-or-in-motion", size=(FULL, 3.2), kind="drawing",
        alt="Carbon dioxide in nine pictures. In the upper line both bonds get shorter and longer together, and there is no dipole arrow at any moment. In the second line one bond is longer than the other one, and the arrow points right, is zero in the middle, and points left. In the third line the molecule is bent up, straight and bent down, and the arrow points up, is zero, and points down.")
def nine(c):
    page(c, FULL, 3.2)
    for x, words in ((4.7, "one end of the swing"), (8.1, "in the middle"), (11.5, "the other end")):
        c.text((x, 7.75), words, size="small", color="mutedtext")
    for k, (u, words) in enumerate(((TOGETHER, ("both bonds", "together")), (AGAINST, ("one longer,", "one shorter")), (BEND, ("bend",)))):
        y = 6.4 - 2.4 * k
        for j, w in enumerate(words):
            c.text((0.2, y + 0.22 * (len(words) - 1) - 0.45 * j), w, pos="right", gap=0, size="small")
        for j, s in enumerate((1, 0, -1)):
            x = 4.7 + 3.4 * j
            places = np.array(LINE) + s * STEP * u
            ball_and_stick(c, (0, 0, 0.95, (x, y)), ["C", "O", "O"], places, STICKS, size=0.9)
            m = dipole(places)
            assert (abs(m).max() < 1e-9) == (k == 0 or s == 0)
            if k == 2:
                pull(c, (x + 1.6, y), (0, 1), LONG * m[2])
            else:
                pull(c, (x, y - 0.68), (1, 0), LONG * m[1])
    c.arrow((0.3, 0.35), (1.2, 0.35), color=DIPOLE, width=2.6)
    c.text((1.35, 0.35), "dipole arrow, from minus to plus", pos="right", gap=0, size="small")
    c.circle((8.0, 0.35), 0.09, color=DIPOLE, fill="white", width=1.5)
    c.text((8.25, 0.35), "no dipole moment", pos="right", gap=0, size="small")
