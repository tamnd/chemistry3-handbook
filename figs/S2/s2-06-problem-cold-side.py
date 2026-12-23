"""S2, Chapter 6, fig:dew-problem-cold-side. A window between a warm room and a cold yard, cut open."""

import numpy as np
from _s2 import CM, Art, box, floor, ground, page, thing
from _s2_06 import WARM, snowy_yard

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-06-problem-cold-side", size=(FULL, 2.5), kind="drawing",
        alt=("A house wall with a window, cut open and seen from the side. On the left is a warm room with a table and a cup. On the right "
             "is a cold yard with snow and a fir tree. The glass of the window has no drops yet. The words are warm room and cold yard."))
def problem_cold_side(c):
    page(c, FULL, 2.5)
    b = (0.05, 0.05, CM * FULL - 0.05, CM * 2.5 - 0.05)

    ground(c, *b, wall=WARM)
    floor(c, b, 1.0)
    a = Art(c)
    snowy_yard(a, 7.0, b[1], b[2], b[3])
    for y, s in ((b[1], 1), (b[3], -1)):                        # the round corners of the frame
        a.shape([(b[2] + 0.02, y - 0.02 * s), *[(b[2] - 0.3 + 0.3 * np.cos(t), y + s * (0.3 - 0.3 * np.sin(t)))
                                                     for t in np.linspace(0, np.pi / 2, 9)]], "#FFFFFF", None)
    thing(Art(c, (3.2, 0.7), 1.25), "table", "wood")
    thing(Art(c, (3.1, 2.75), 0.62), "cup", "pottery")
    for y0, y1 in ((0.07, 1.95), (5.0, 6.28)):
        a.shape(box(6.45, y0, 7.1, y1, 0.02), "#D8A183", "#7A4B22", 1.4)
    for y0, y1 in ((1.95, 2.2), (4.75, 5.0)):
        a.shape(box(6.5, y0, 7.05, y1, 0.02), "#C98B4E", "#7A4B22", 1.2)
    a.shape(box(6.7, 2.2, 6.86, 4.75, 0.01), "#BFE4F3", "#4A9CC7", 1.4)
    a.word((3.2, 5.4), "warm room")
    a.word((8.85, 5.5), "cold yard")
    c.path(box(*b, 0.3), closed=True, color="#C9B99C", width=1.0, layer=2)
