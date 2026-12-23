"""S2, Chapter 8, fig:six-lab-fold-steps-1. Steps 1 to 3 of the lab: three folds."""

import math

from _s2 import TABLE, page, strip, Art
from _s2_08 import bend, crease, paper

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-08-lab-fold-steps-1", size=(FULL, 3.4), kind="drawing",
        alt="Three pictures, each with the paper before the fold and after it. One: a round paper with a dashed line through its middle, then "
            "half a round paper. Two: the half with two dashed lines that make three equal parts, then one part, a thick piece of cake. "
            "Three: this part with a dashed line through its middle, then a thin piece of cake.")
def lab_fold_steps_1(c):
    page(c, FULL, 3.4)
    boxes = strip(c, 3, FULL, 3.4, wall=TABLE)
    a = Art(c)
    x, y = boxes[0][:2]
    paper(Art(c, (x + 2.3, y + 5.85)), 1.6, 0, 360)
    crease(a, (x + 0.7, y + 5.85), (x + 3.9, y + 5.85))
    bend(a, [(x + 2.3, y + 4.75), (x + 2.75, y + 5.7), (x + 2.35, y + 6.9)])
    paper(Art(c, (x + 2.3, y + 1.15)), 1.6, 0, 180, layers=2)
    x, y = boxes[1][:2]
    top = Art(c, (x + 2.15, y + 4.9))
    paper(top, 1.75, 0, 180, layers=2)
    for t in (60, 120):
        crease(top, (0, 0), (1.75 * math.cos(math.radians(t)), 1.75 * math.sin(math.radians(t))))
    bend(top, [(1.35, 0.3), (1.0, 0.95), (0.1, 1.2)])
    bend(top, [(-1.35, 0.3), (-1.2, 0.8), (-0.45, 0.85)])
    paper(Art(c, (x + 2.15, y + 0.8)), 2.0, 60, 120, layers=4)
    x, y = boxes[2][:2]
    top = Art(c, (x + 2.15, y + 4.7))
    paper(top, 2.2, 60, 120, layers=4)
    crease(top, (0, 0), (0, 2.2))
    bend(top, [(0.75, 1.7), (0.3, 1.2), (-0.5, 1.45)])
    paper(Art(c, (x + 2.15, y + 0.8)), 2.2, 75, 105, layers=5)
    for b in boxes:
        bend(a, [(b[0] + 2.15, b[1] + (4.05 if b is not boxes[2] else 4.35)), (b[0] + 2.18, b[1] + 3.75), (b[0] + 2.15, b[1] + 3.35)], "#5B6472", 3.0)
