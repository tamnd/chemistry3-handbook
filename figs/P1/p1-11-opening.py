"""P1, Chapter 11, fig:sha-opening. Four balloons tied at one point, free and pressed flat."""

import numpy as np
from _p1_11 import balloons

from chb.figlib import FULL, domains, figure

FLAT = [(np.cos(a), np.sin(a), 0) for a in np.radians([45, 135, 225, 315])]


@figure("p1-11-opening", size=(FULL, 2.35), panels=3, share=False, ratios=(1, 1, 1), kind="drawing",
        alt="Four balloons that are tied at one point, three times. First they are free and point to four corners in "
            "space, one up and three down. Then a board presses them on a table, and seen from above they make a flat cross. "
            "Then the board is gone and they have the first shape again.")
def opening(a, b, c):
    for panel, words in ((a, "tied and let go"), (c, "the board is gone")):
        balloons(panel, domains.directions(4)[0], turn=28, tilt=10, scale=1.0)
        panel.caption = words
    balloons(b, FLAT, turn=0, tilt=0, scale=0.92)
    b.rounded_rect(-1.68, -1.68, 1.68, 1.68, 0.12, color="ink", width=1.0, fill="#9FB4C0", opacity=0.22)
    b.caption = "under a board, from above"
