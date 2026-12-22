"""F1, Chapter 9, fig:eig-prob-far-levels. How far the lower level goes down against the gap, exact and by the short formula."""

import numpy as np

from _f1_09 import FIRST, SECOND
from _f1_09e import down

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


@figure("f1-09-prob-far-levels", size=(WIDE, 2.5), kind="graph",
        alt="Two falling curves against the gap from 0 to 20. The exact one starts at 1 and is at 0.19 for a gap of 5. The dashed one, the "
            "short formula, comes from above, meets 1 at a gap of 1, and joins the exact one for gaps of more than about 6.")
def prob_far_levels(c):
    f = ph.Frame(c, (0, 21), (0, 1.1), box=(0, 0, 8.2, 4.4))
    for y in (0.2, 0.4, 0.6, 0.8, 1.0):
        c.path([f(0, y), f(20, y)], color="light", width=0.6)
    for x in (5, 10, 15, 20):
        c.path([f(x, 0), f(x, 1.05)], color="light", width=0.6)
    f.axes("", "", xticks=(0, 5, 10, 15, 20), yticks=(0, 0.2, 0.4, 0.6, 0.8, 1.0), over=0.2)
    g = np.linspace(0, 20, 161)
    c.path([f(x, 1 / x) for x in np.linspace(0.95, 20, 161)], color=SECOND, width=1.4, dash="dashed")
    c.path([f(x, down(x)) for x in g], color=FIRST, width=1.8)
    c.text((1.35, 3.7), "short formula", pos="right", gap=0, color=SECOND)
    c.text((0.18, 1.0), "exact", pos="right", gap=0, color=FIRST)
    c.text((0, 4.95), "step down of the lower level (units of the coupling)", pos="right", gap=0)
    c.text((4.1, -0.95), "gap (units of the coupling)", pos="center", gap=0)
    c.view(-0.9, 8.9, -1.25, 5.25)
