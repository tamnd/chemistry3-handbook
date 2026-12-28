"""Three magnesium ions and two aluminium ions pass each other in the layer of spinel."""

from _m2_making import *


@figure("m2-12-ions-pass-each-other", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="A layer of spinel between magnesium oxide on the left and aluminium oxide on the right. Three magnesium ions with two charges each walk to the right. Two aluminium ions with three charges each walk to the left. Below: three times two is six charges to the right, two times three is six charges to the left.")
def passing(c):
    page(c, FULL, 2.4)
    y0, y1 = 1.35, 5.25
    block(c, 0.3, y0, 3.5, y1, MGO)
    block(c, 3.5, y0, 9.95, y1, SPI, 0.86)
    block(c, 9.95, y0, 13.15, y1, ALO)
    for x in (3.5, 9.95):
        c.segment((x, y0), (x, y1), color=EDGE, width=1.0)
    c.text((1.9, 5.6), r"$\mathrm{MgO}$")
    c.text((6.72, 5.6), "$\\mathrm{MgAl_2O_4}$, the layer")
    c.text((11.55, 5.6), r"$\mathrm{Al_2O_3}$")
    for k in range(3):
        y = 4.8 - 1.5 * k
        ion(c, 4.5 + 0.7 * k, y, "Mg2+", 0.95)
        c.arrow((4.95 + 0.7 * k, y), (7.3 + 0.7 * k, y), color=POS, width=1.7)
    for k in range(2):
        y = 4.05 - 1.5 * k
        ion(c, 8.9 - 0.7 * k, y, "Al3+", 0.95)
        c.arrow((8.45 - 0.7 * k, y), (6.1 - 0.7 * k, y), color=OTHER, width=1.7)
    words(c, 3.5, 0.75, r"3 $\mathrm{Mg^{2+}}$ to the right: $3 \times 2 = 6$ charges", "right", POS)
    words(c, 3.5, 0.27, r"2 $\mathrm{Al^{3+}}$ to the left: $2 \times 3 = 6$ charges", "right", OTHER)
