"""F7, Chapter 2, fig:knd-line-or-cube. The two kinds of molecules that the path sends away first, and one that goes on."""

import math

from _f7 import TURN, page
from _f7_02 import read, show

from chb.figlib import FULL, figure


@figure("f7-02-line-or-cube-first", size=(FULL, 2.2), kind="molecule-3d",
        alt="Three molecules side by side. Carbon dioxide stands upright on a line with a bent arrow around it: any angle fits. Methane has four blue axes with filled triangles, one through each hydrogen atom. Ammonia has one such axis: it goes on to question 3.")
def three(c):
    page(c, FULL, 2.2)
    columns = ((2.2, "a line", "any angle fits"), (6.73, "a cube", "four axes of order three"), (11.25, "neither", "one axis: on to question 3"))
    for x, head, foot in columns:
        c.text((x, 5.2), head)
        c.text((x, 0.35), foot, size="footnotesize")
    for x in (4.45, 9.0):
        c.segment((x, 0.2), (x, 5.4), color="light", width=0.7)
    x = columns[0][0]
    show(c, read("carbon-dioxide", (1, 0, 0)), (0, 0, 0.8, (x, 2.75)))
    for s in (1, -1):
        c.segment((x, 2.75 + s * 1.4), (x, 2.75 + s * 2.05), color=TURN, width=1.3)
    c.path([(x + 0.8 * math.cos(math.radians(a)), 4.55 + 0.17 * math.sin(math.radians(a))) for a in range(-250, 71, 8)], color=TURN, width=1.3, arrow="->")
    methane = read("methane")
    show(c, methane, (24, 20, 1.0, (columns[1][0], 2.75)), [("a", p, 3, 1.55) for p in methane[1][1:]])
    show(c, read("ammonia"), (90, 18, 1.15, (columns[2][0], 2.75)), [("a", (0, 1, 0), 3, 1.35)])
