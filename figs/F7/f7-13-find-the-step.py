"""F7, Chapter 13, fig:wlp-find-step. A honeycomb and a blue copy: the arrow to the neighbour does not fit, the step does."""

import numpy as np
from _f7_13 import FLOORS, RIGHT, STEP, TURN, WRONG, floor, page

from chb.figlib import FULL, figure


@figure("f7-13-find-the-step", size=(FULL, 2.45), kind="drawing",
        alt="Two frames with a grey net of hexagons and a blue copy of it. On the left the copy is pushed from one corner to the neighbour corner, and most of its lines fall between the grey ones. On the right it is pushed by the distance of two cells, and all lines fit.")
def f(c):
    page(c, FULL, 2.45)
    a = 0.62
    steps = a * np.array(FLOORS["honeycomb"][0])
    for x, push, words, color in ((0.15, (0.0, a), "from a corner to its neighbour: no step", WRONG), (6.95, tuple(steps[1]), "from cell to cell: a step", RIGHT)):
        box = (x, 0.75, x + 6.35, 6.0)
        floor(c, "honeycomb", box, a, origin=(x + 1.4, 2.4), line="muted", width=2.6)
        floor(c, "honeycomb_line", box, a, origin=(x + 1.4 + push[0], 2.4 + push[1]), line=TURN, width=1.1)
        at = (x + 1.4 + 2 * steps[0][0], 2.4 + 2 * steps[0][1] + (a if color == RIGHT else a))
        c.arrow(at, (at[0] + push[0], at[1] + push[1]), color=STEP, width=2.4)
        c.text((x + 3.17, 0.35), words, size="small", color=color)
