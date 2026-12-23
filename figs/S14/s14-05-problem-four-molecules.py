"""S14, Chapter 5, fig:une-problem-four-molecules. Four molecules in their shapes: which of them have two ends?"""

from _s14 import page
from _s14_05b import FOUR
from _s14_06 import shape
from chb.figlib import FULL, figure


@figure("s14-05-problem-four-molecules", size=(FULL, 1.75), kind="molecule-3d",
        alt="Four molecules as balls and sticks. C with four F at the corners of a tetrahedron. C with one H on top and three F below. C with two S on one line. O on "
            "top with two F below, bent.")
def four(c):
    page(c, FULL, 1.75)
    for k, (name, middle, ends, orders, turn, tilt, places, _) in enumerate(FOUR):
        x = (1.8, 5.15, 8.5, 11.8)[k]
        shape(c, len(ends), 0, places=places[:len(ends)], turn=turn, tilt=tilt, scale=0.95, at=(x, (2.45, 2.45, 2.45, 2.95)[k]), centre=middle, ends=ends, orders=orders,
              bond=1.25 if k != 2 else 1.2)
        c.label((x, 0.5), rf"\mathrm{{{name}}}", pos="center")
