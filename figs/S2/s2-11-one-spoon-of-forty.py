"""S2, Chapter 11, fig:jrn-one-spoon-of-forty. Forty spoons of water; one of them is not salty."""

from _s2 import Art, box, oval, page, spoon
from _s2_11 import SEA_EDGE

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-11-one-spoon-of-forty", size=(FULL, 3.2), kind="drawing",
        alt="Forty equal spoons with water in four rows of ten. The water in thirty-nine spoons is dark blue and stands for salty water. The water in one "
            "spoon, in the third row, is light blue and has a yellow ring. It stands for the water that is not salty.")
def one_spoon_of_forty(c):
    page(c, FULL, 3.2)
    h = 2.54 * 3.2 - 0.05
    a = Art(c)
    a.shape(box(0.05, 0.05, 13.4, h, 0.3), "#FFFFFF", "#C9B99C", 1.0)
    for k in range(40):
        x, y = 0.88 + 1.3 * (k % 10), h - 1.95 - 1.96 * (k // 10)
        q = Art(c, (x, y), 0.44)
        one = k == 26
        if one:
            a.shape(oval((x, y + 0.92), 0.56, 0.95), "#FFE9A8", "#E8A317", 2.4)
        spoon(q, "metal")
        q.shape(oval((0, 3.2), 0.5, 0.7), "#D9F2FC" if one else "#2F7FB5", "#6FA9C6" if one else SEA_EDGE, 1.0)
