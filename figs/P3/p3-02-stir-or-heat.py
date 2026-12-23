"""P3, Chapter 2, fig:acc-stir-or-heat. Two cups, two ways, one state."""

from _p3 import HEAT, STOCK, STRUT, WORK, page
from _p3_01 import cup, slab
from _p3_02 import BRASS, STEEL, WATER, WATER_C

from chb.figlib import FULL, figure

W, H = FULL, 2.5
ENERGY = 250 * WATER_C * 1.0
assert round(ENERGY) == 1045


@figure("p3-02-stir-or-heat", size=(W, H), kind="drawing",
        alt="Two cups with 250 grams of water that go from 20 to 21 degrees Celsius. Left: a paddle does 1045 joules of work on the water. Right: a hot plate gives 1045 joules of heat. Arrows go from both cups "
            "to one box in the middle: one state, 21 degrees, 1045 joules more.")
def two_cups(c):
    page(c, W, H)
    for x, colour, words, amount in ((2.0, WORK, "stirred", "$w = +1045$ J"), (11.3, HEAT, "heated", "$q = +1045$ J")):
        cup(c, x, 1.5, 2.1, 1.9, WATER, handle=False)
        c.text((x, 5.85), STRUT + words, color=colour)
        c.text((x, 0.35), amount, color=colour)
    c.segment((2.0, 1.95), (2.0, 4.9), color="ink", width=1.8)
    c.polygon([(1.5, 1.85), (2.5, 1.85), (2.5, 2.2), (1.5, 2.2)], fill="white", color=BRASS, width=1.2)
    c.path([(1.45, 4.5), (1.7, 4.25), (2.3, 4.25), (2.55, 4.45)], color=WORK, width=1.5, smooth=True)
    c.arrow((2.48, 4.38), (2.62, 4.62), color=WORK, width=1.5)
    slab(c, 10.0, 1.05, 2.6, 0.38, STEEL)
    for dx in (-0.5, 0.0, 0.5):
        c.arrow((11.3 + dx, 1.3), (11.3 + dx, 2.1), color=HEAT, width=1.6)
    c.rounded_rect(4.65, 2.0, 8.75, 4.35, 0.15, color=STOCK, width=1.5, fill="white")
    c.text((6.7, 3.95), STRUT + "one state")
    c.text((6.7, 3.4), STRUT + "250 g of water, 21 °C")
    c.text((6.7, 2.55), r"$\Delta U = +1045$ J", color=STOCK)
    c.arrow((3.25, 3.15), (4.55, 3.15), color="ink", width=1.2)
    c.arrow((10.05, 3.15), (8.85, 3.15), color="ink", width=1.2)
