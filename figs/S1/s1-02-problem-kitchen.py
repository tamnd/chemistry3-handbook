"""S1, Chapter 2, fig:mat-problem-kitchen. Problem: which of five materials is not in this kitchen?"""

from _s1 import Art, ground, page, thing
from _s1_02 import cup

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-02-problem-kitchen", size=(FULL, 2.5), kind="drawing",
        alt="A small kitchen. On a wooden table stand a clear jar and a cream cup with a blue line. A pan that shines hangs on the wall. A wooden chair stands on the left, and a cream plate stands on a "
            "wooden shelf on the right.")
def problem_kitchen(c):
    page(c, FULL, 2.5)
    a = ground(c, 0.05, 0.05, 13.41, 6.3, floor=1.1)
    thing(Art(c, (2.2, 0.5), 1.35), "chair", "wood")
    thing(Art(c, (6.6, 0.4), 1.5), "table", "wood")
    thing(Art(c, (5.9, 2.75), 0.85), "jar", "glass")
    cup(Art(c, (7.4, 2.75), 0.75), "pottery")
    a.dot((9.65, 5.68), 0.1)
    thing(Art(c, (10.6, 3.9), 0.95, turn=90), "pan", "metal")
    a.made([(11.2, 2.2), (13.2, 2.2), (13.2, 2.5), (11.2, 2.5)], "wood")
    thing(Art(c, (12.2, 2.5), 0.8), "plate", "pottery")
