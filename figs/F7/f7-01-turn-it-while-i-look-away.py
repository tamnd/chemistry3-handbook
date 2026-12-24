"""F7, Chapter 1, fig:kal-game. The game: a windmill before, two closed eyes, and the windmill after a turn by one third."""

import math

import numpy as np
from _f7 import around, page
from _f7_01 import DARK, windmill

from chb.figlib import FULL, figure


@figure("f7-01-turn-it-while-i-look-away", size=(FULL, 1.9), kind="story",
        alt="Three pictures. Before: a windmill with three bent blades and a small red mark on the upper blade. Then two closed eyes and an arrow for a turn. After: the same windmill, with the mark on the lower left blade.")
def game(c):
    page(c, FULL, 1.9)
    windmill(c, (2.3, 2.7), 1.6, dot=0)
    windmill(c, (11.1, 2.7), 1.6, dot=1)
    for x in (6.1, 7.3):
        t = np.radians(np.linspace(200, 340, 20))
        c.path([(x + 0.45 * math.cos(u), 3.6 + 0.35 * math.sin(u)) for u in t], color=DARK, width=1.8)
        for d in (230, 270, 310):
            u = math.radians(d)
            c.segment((x + 0.45 * math.cos(u), 3.6 + 0.35 * math.sin(u)), (x + 0.65 * math.cos(u), 3.6 + 0.6 * math.sin(u)), color=DARK, width=1.0)
    around(c, (6.7, 1.75), 0.75, 150, 240)
    c.text((6.7, 1.75), "?", size="large")
    for x, t in ((2.3, "before"), (6.7, "eyes closed"), (11.1, "after")):
        c.text((x, 0.35), t)
