"""P7, Chapter 8, fig:wal-zero-total-current. Several flows, one sum that is zero, one voltage."""

from _p7 import ANION, CATION, GREY, page
from _p7_08 import CL, GOOD, K, NA
from _p7_ideas import box, link

from chb.figlib import FULL, figure


@figure("p7-08-zero-total-current", size=(FULL, 2.4), kind="drawing",
        alt="A map. Three boxes on the left: potassium goes out, sodium comes in, chloride follows its own balance. Arrows lead to a box in the middle: the "
            "sum of the charges that cross is zero. An arrow leads on to the box one voltage. A bent arrow goes back from it to the three flows: the "
            "voltage changes each flow.")
def total(c):
    page(c, FULL, 2.4)
    left = [box(c, 2.3, y, 3.9, 0.85, w, col) for y, w, col in ((5.3, K + " goes out", CATION), (4.0, NA + " comes in", CATION), (2.7, CL + " with its own balance", ANION))]
    m = box(c, 7.35, 4.0, 3.3, 1.35, ["sum of the charges", "that cross: zero"], GREY, strong=True)
    v = box(c, 11.75, 4.0, 2.6, 1.0, "one voltage", GOOD)
    for b in left:
        link(c, b, m)
    link(c, m, v)
    c.path([(11.75, 3.45), (11.75, 1.35), (2.3, 1.35), (2.3, 2.2)], color="ink", width=0.9, arrow="->")
    c.text((7.0, 1.35), r"\strut the voltage changes each flow, until the sum is zero", pos="below", gap=2, color="mutedtext")
