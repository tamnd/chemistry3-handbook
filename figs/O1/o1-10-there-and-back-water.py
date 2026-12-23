"""O1, Chapter 10, fig:alk-there-and-back. One drawn path between the alkene and the alcohol, with an arrow for each direction."""

import math

from _o1_10 import GREY, HIGH, LOW, POOR, mid, page, words

from chb.figlib import FULL, figure

H = 3.0
XS = (2.0, 4.1, 5.9, 7.4, 8.9, 10.0, 11.5)
LEVEL = (2.9, 5.6, 4.6, 5.0, 3.5, 3.9, 2.3)


@figure("o1-10-there-and-back-water", size=(FULL, H), kind="energy-profile",
        alt="A path over three hills between 2-methylpropene with water on the left and 2-methylpropan-2-ol on the right. The highest hill stands beside the alkene, and the "
            "valley behind it is the tertiary cation. An arrow to the right above the path says: cold and much water. An arrow to the left says: heat, and "
            "the alkene leaves as a gas.")
def there(c):
    page(c, FULL, H)
    pts = [(XS[0] - 0.8, LEVEL[0])]
    for i in range(6):
        for k in range(41):
            u = k / 40
            pts.append((XS[i] + u * (XS[i + 1] - XS[i]), LEVEL[i] + (LEVEL[i + 1] - LEVEL[i]) * (1 - math.cos(math.pi * u)) / 2))
    c.curve([*pts, (XS[-1] + 0.8, LEVEL[-1])], color="accent")
    mid(c, "2-methylpropene", 1.6, 1.85, bond=0.6)
    words(c, 2.75, 1.75, "+ water")
    mid(c, "2-methylpropan-2-ol", 11.6, 1.15, bond=0.6)
    words(c, XS[2], LEVEL[2] - 0.4, "tertiary cation", POOR)
    words(c, XS[4] - 0.1, LEVEL[4] - 0.4, r"with $\mathrm{OH_2^{+}}$", GREY)
    c.path([(3.3, 6.75), (10.6, 6.75)], color=LOW, width=1.1, arrow="->")
    words(c, 6.95, 7.1, "cold, much water", LOW)
    c.path([(9.6, 1.1), (3.6, 1.1)], color=HIGH, width=1.1, arrow="->")
    words(c, 6.6, 0.72, "heat, and the alkene leaves as a gas", HIGH)
    words(c, 0.1, 7.1, "drawn, not measured", GREY, "right")
