"""S2, Chapter 2, fig:thw-problem-what-melts. Six things on a hot day: chocolate, a stone, butter, a spoon, ice, a candle."""

import numpy as np
from _s2 import MATERIALS, box, cards, oval, page, shadow, spoon, thing
from _s2_02 import plate
from _s2_ice import block

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-02-problem-what-melts", size=(FULL, 3.1), kind="drawing",
        alt=("Six cards. A: a bar of brown chocolate. B: a grey stone. C: a piece of yellow butter on a plate. D: a metal spoon. E: a block "
             "of ice. F: a white candle that does not burn."))
def problem_what_melts(c):
    page(c, FULL, 3.1)
    one, two, three, four, five, six = cards(c, 3.1, "ABCDEF", per=3)
    fill, line, pale = MATERIALS["chocolate"]
    q = one.sub((0, 0.35))
    q.shape(box(-1.3, 0, 1.3, 1.35, 0.08), fill, line, 1.4)
    for i in range(4):
        for j in range(2):
            q.shape(box(-1.2 + 0.61 * i, 0.09 + 0.6 * j, -0.65 + 0.61 * i, 0.63 + 0.6 * j, 0.06), pale, line, 1.0)
    thing(two.sub((0, 0.3), 1.15), "stone", "stone")
    plate(three.sub((0, 0.5)), 1.4)
    q = three.sub((-0.1, 0.42))
    q.shape([(-0.8, 0), (0.55, 0), (0.55, 0.62), (-0.8, 0.62)], "#F9E07A", "#B5891B", 1.3)
    q.shape([(-0.8, 0.62), (0.55, 0.62), (0.95, 0.9), (-0.4, 0.9)], "#FDF0AE", "#B5891B", 1.3)
    q.shape([(0.55, 0), (0.95, 0.3), (0.95, 0.9), (0.55, 0.62)], "#EFCB4E", "#B5891B", 1.3)
    spoon(four.sub((-0.1, 0.3), 0.62), "metal")
    block(five.sub((-0.1, 0.35), 1.0), 0.0, puddle=0)
    shadow(six, 0.6, y=0.12)
    six.shape(box(-0.36, 0.1, 0.36, 1.85, 0.08), "#FBF4E6", "#8C8676", 1.4)
    six.shape(oval((0, 1.82), 0.36, 0.1), "#FFFDF6", "#8C8676", 1.2)
    six.stroke([(0, 1.82), (0.02, 2.05), (0.07, 2.2)], "#23262E", 2.0)
