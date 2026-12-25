"""B1, Chapter 9, fig:inh-check-find. Four tubes: which substance slows the enzyme?"""

from _b1 import page
from _b1_03 import graph
from _b1_08 import line, plain, say
from _b1_09 import BRAKE, FREE
from chb.figlib import FULL, figure


@figure("b1-09-check-find-the-brake", size=(FULL, 2.7), kind="graph",
        alt="Product against time for four tubes, straight lines from zero. Tube 1 with nothing added and tube 2 with substance Q lie on one line. Tube 3 with substance R and tube 4 with half of the enzyme lie on one line with half of the slope.")
def draw(c):
    page(c, FULL, 2.7)
    at = graph(c, 1.35, 1.35, 7.6, 4.6, (0, 10), (0, 2.2), (0, 2, 4, 6, 8, 10), (0, 0.5, 1, 1.5, 2), "time in minutes", "product in mmol/L", fx=plain, fy=plain)
    for slope, one, two, inks in ((0.2, "tube 1: nothing added", "tube 2: with Q", ("ink", "#1D4ED8")), (0.1, "tube 3: with R", "tube 4: half of the enzyme", (BRAKE, FREE))):
        line(c, at, lambda t, a=slope: a * t, 0, 10, inks[0], 4.2)
        line(c, at, lambda t, a=slope: a * t, 0, 10, "white", 2.0)
        line(c, at, lambda t, a=slope: a * t, 0, 10, inks[1], 1.7, "dashed")
        x, y = at(10, 10 * slope)
        c.segment((x + 0.25, y + 0.2), (x + 0.75, y + 0.2), color=inks[0], width=4.2)
        c.segment((x + 0.25, y - 0.3), (x + 0.75, y - 0.3), color=inks[1], width=1.7, dash="dashed")
        say(c, (x + 0.75, y + 0.2), one, "right")
        say(c, (x + 0.75, y - 0.3), two, "right")
