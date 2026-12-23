"""S2, Chapter 6, fig:dew-lab-cans-steps-1. Steps 1 to 3 of the lab: carry, wipe dry, set on white paper."""

from _s2 import Art, page, person, spline, strip
from _s2_06 import paper, reach
from _s2_can import can

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-06-lab-cans-steps-1", size=(FULL, 3.0), kind="drawing",
        alt=("Three pictures at a table. One: the grandfather holds one can in each hand over the table. Two: he wipes a can dry with a "
             "folded towel, and the other can stands beside it. Three: both cans stand dry on two pieces of white kitchen paper in the "
             "middle of the table."))
def lab_cans_steps_1(c):
    page(c, FULL, 3.0)
    hold = []


    def behind(k, b):
        if k < 2:
            hold.append(person(c, "grandfather", ((b[0] + b[2]) / 2, b[1] + 1.05), 0.62, left=None, right=None, look=(0, -1.0), legs=False))


    one, two, three = strip(c, 3, FULL, 3.0, top=3.1, behind=behind)
    x, y = (one[0] + one[2]) / 2, one[1]
    for s in (-1, 1):
        can(Art(c, (x + 1.05 * s, y + 0.95), 0.72))
        reach(hold[0], "grandfather", s, (x + 1.2 * s, y + 2.2))
    x, y = (two[0] + two[2]) / 2, two[1]
    can(Art(c, (x - 1.15, y + 0.7), 0.72))
    can(Art(c, (x + 0.55, y + 0.7), 0.72))
    Art(c, (x + 0.75, y + 1.35)).shape(spline([(-0.75, 0.0), (-0.6, 0.62), (0.1, 0.75), (0.85, 0.6), (0.95, -0.05), (0.35, -0.3), (-0.4, -0.22)]), "#F4A9A0", "#A5463C", 1.3)
    Art(c, (x + 0.75, y + 1.35)).stroke([(-0.4, 0.45), (-0.1, 0.1), (0.0, -0.2)], "#A5463C", 1.1)
    reach(hold[1], "grandfather", -1, (x - 0.95, y + 2.45))
    reach(hold[1], "grandfather", 1, (x + 1.0, y + 1.85))
    x, y = (three[0] + three[2]) / 2, three[1]
    for s in (-1, 1):
        a = Art(c, (x + 1.02 * s, y + 1.3), 0.9)
        paper(a)
        can(a.sub((0, -0.02), 0.85))
