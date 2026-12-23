"""S15, Chapter 6, fig:lou-misconception-block. Four boxes for the products of nitrogen and hydrogen. One is right."""

from _s15 import page
from _s15_06 import crowd

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

BOXES = ({"N2H6": 1}, {"NH3": 2}, {"NH3": 2, "H2": 3}, {"NH3": 1})
ch.conserved({"N2": 1, "H2": 3}, BOXES[1])


@figure("s15-06-misconception-block", size=(FULL, 1.65), kind="drawing",
        alt="Four boxes. 1: one block of two N and six H. 2: two molecules of NH3. 3: two molecules of NH3 and three of H2. 4: one molecule of NH3.")
def f(c):
    page(c, FULL, 1.65)
    for k, stuff in enumerate(BOXES):
        x = 0.3 + 3.3 * k
        crowd(c, x, 0.3, x + 3.0, 3.3, stuff, r=0.27, seed=(2, 5, 9, 3)[k])
        c.text((x + 1.5, 3.7), str(k + 1), size="large")
