"""F1, Chapter 9, fig:eig-prob-four-boxes. The four kinds of atoms of a filter for three hours, with letters for the reader to name."""

import numpy as np

from _f1_09 import FIRST, KEEP, OTHER, SECOND
from _f1_09e import RADON, later

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


@figure("f1-09-prob-four-boxes", size=(WIDE, 2.7), kind="graph",
        alt="Four curves against the time from 0 to 180 minutes. P starts at 1,000 and is gone after 20 minutes. Q climbs to about 750 at 11 "
            "minutes and falls. R climbs to about 320 at 40 minutes and falls. S starts flat, climbs, and comes near to 1,000.")
def prob_four_boxes(c):
    f = ph.Frame(c, (0, 185), (0, 1060), box=(0, 0, 8.2, 4.8))
    for y in (250, 500, 750, 1000):
        c.path([f(0, y), f(180, y)], color="light", width=0.6)
    f.axes("", "", xticks=(0, 30, 60, 90, 120, 150, 180), yticks=(0, 250, 500, 750, 1000), over=0.2)
    t = np.linspace(0, 180, 361)
    y = np.array([later(RADON, (1000, 0, 0, 0), a) for a in t])
    for j, (name, colour, at) in enumerate((("P", KEEP, (4, 930)), ("Q", FIRST, (24, 700)), ("R", SECOND, (52, 345)), ("S", OTHER, (90, 800)))):
        c.path([f(a, b) for a, b in zip(t, y[:, j], strict=True)], color=colour, width=1.7)
        c.text(f(*at), name, pos="right", gap=0, color=colour)
    c.text((0, 5.35), "atoms on the filter", pos="right", gap=0)
    c.text((4.1, -0.95), "time (min)", pos="center", gap=0)
    c.view(-0.95, 8.9, -1.25, 5.65)
