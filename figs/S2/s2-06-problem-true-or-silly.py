"""S2, Chapter 6, fig:dew-problem-true-or-silly. Four sentences with a picture each."""

import numpy as np
from _s2 import cards, page
from _s2_06 import dewy_grass, white_mirror
from _s2_can import can, ring

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-06-problem-true-or-silly", size=(FULL, 1.9), kind="drawing",
        alt=("Four cards. A: blades of grass with clear drops. B: a can and half an orange. C: a white mirror. D: a can with clear drops in "
             "a wet ring."))
def problem_true_or_silly(c):
    page(c, FULL, 1.9)
    one, two, three, four = cards(c, 1.9, "ABCD")
    dewy_grass(one.sub((0, 0.1)), -1.0, 1.0, h=2.6, n=5, seed=3)
    can(two.sub((-0.5, 0.15), 1.0))
    two.dot((0.85, 0.65), 0.52, "#F39A2B", "#A85A10", 1.3)
    two.dot((0.85, 0.65), 0.42, "#FFD08A", "#F39A2B", 1.0)
    for k in range(6):
        t = 1.047 * k
        two.stroke([(0.85, 0.65), (0.85 + 0.4 * np.cos(t), 0.65 + 0.4 * np.sin(t))], "#F39A2B", 1.2, soft=False)
    white_mirror(three.sub((-1.0, 0.35), 0.8), 2.5, 2.7, smile=False)
    a = four.sub((0, 0.15), 1.05)
    ring(a, 1.1)
    can(a, wet=0.8)
