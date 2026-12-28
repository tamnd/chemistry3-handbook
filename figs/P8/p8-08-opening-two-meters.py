"""P8, Chapter 8: one glass of soap water between a meter for the current and a meter for the pressure of its particles."""

from _p8_08 import (BACK, EDGE, FULL, GLASS, GREY, HEAD, METAL, OIL, OILEDGE, WATER, figure, glass, math, page, polar, rect, says,
                    tint, words)

IONS, SINGLE, SHOWN = 80, 198, 66            # mmol/L of ions, and the two pressures in kPa
assert round(2 * 0.040 * 8.314462618 * 298.15) == SINGLE


@figure("p8-08-opening-two-meters", size=(FULL, 3.6), kind="apparatus",
        alt="A glass of clear soap water with 40 millimoles in a litre stands between two instruments. On the left two metal plates in "
            "the water lead to a dial whose needle stands far to the right: the water carries current well. On the right a wall that "
            "lets only water through leads to a column for the pressure. A dashed mark at 198 kilopascals shows what 80 millimoles of "
            "particles would give. The column reaches only 66.")
def meters(c):
    page(c, FULL, 3.6)
    c.segment((0.2, 0.9), (13.26, 0.9), color=GREY, width=1.4)
    # the glass
    glass(c, 5.1, 0.98, 8.3, 5.6, 4.5)
    words(c, 6.7, 2.55, ["clear soap water", "40 mmol in a litre"])
    # the dial
    rect(c, 0.5, 4.6, 4.3, 7.6, METAL, 1.4, tint(GLASS, 0.75))
    mid = (2.4, 5.15)
    c.arc(mid, 1.7, 25, 155, color="ink", width=1.2)
    for k in range(6):
        a = 155 - 26 * k
        c.segment(polar(mid, a, 1.7), polar(mid, a, 1.9), width=1.0)
    c.segment(mid, polar(mid, 42, 1.6), color=HEAD, width=2.2)
    c.circle(mid, 0.12, fill="ink", color="ink")
    words(c, 2.4, 8.05, "How well does it carry current?")
    words(c, 2.4, 3.85, ["well: the soap has", "gone into ions,", f"{IONS} mmol in a litre"])
    for x, y in ((5.6, 7.0), (6.1, 6.2)):
        c.path([(4.3, y), (x, y), (x, 4.9)], color=METAL, width=1.3)
        rect(c, x - 0.07, 3.35, x + 0.07, 4.9, METAL, 1.0, tint(METAL, 0.3))
    # the pressure
    x0, x1, y0 = 10.3, 11.0, 2.0
    k = 5.0 / 220
    rect(c, x0, y0, x1, y0 + 220 * k, METAL, 1.4)
    rect(c, x0, y0, x1, y0 + SHOWN * k, None, 0, tint(WATER, 0.45), BACK)
    c.segment((x0, y0 + SHOWN * k), (x1, y0 + SHOWN * k), color=EDGE, width=1.8)
    c.segment((x0 - 0.25, y0 + SINGLE * k), (x1 + 0.25, y0 + SINGLE * k), color=OILEDGE, width=1.6, dash="dashed")
    words(c, x1 + 0.3, y0 + SINGLE * k, ["198 kPa", "if all swim", "singly"], pos="right", colour=OILEDGE)
    words(c, x1 + 0.3, y0 + SHOWN * k, "66 kPa", pos="right", colour=EDGE)
    c.path([(7.7, 3.3), (9.2, 3.3), (9.2, 1.55), ((x0 + x1) / 2, 1.55), ((x0 + x1) / 2, y0)], color=METAL, width=2.4)
    rect(c, 7.5, 2.95, 7.7, 3.65, OILEDGE, 1.2, tint(OIL, 0.4))
    words(c, 10.75, 8.05, "How many particles are in it?")
    says(c, 13.2, 0.45, "computed for this chapter, not measured")
    assert math.isclose(k * 220, 5.0)
