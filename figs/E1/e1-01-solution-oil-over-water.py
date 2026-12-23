"""E1, Chapter 1, fig:soa-solution-oil. The wall of a bubble with two skins, and soap at the border of oil and water."""

from _e1 import page, surfactant, water
from _e1_01 import FAT, FILL, STRUT, tint

from chb.figlib import FULL, figure


@figure("e1-01-solution-oil-over-water", size=(FULL, 2.0), kind="drawing",
        alt="Left: a layer of water with air above and below. Soap stands on both of its sides, heads in the water, tails in the air. Right: oil on water. "
            "Soap stands at the border, heads in the water below, tails in the oil above.")
def oil_over_water(c):
    page(c, FULL, 2.0)
    x0, x1 = 0.4, 6.1
    water(c, x0, 2.05, x1, 3.2, skin=False)
    for j in range(8):
        x = x0 + 0.36 + 0.71 * j
        for y, a in ((2.98, 90), (2.27, 270)):
            surfactant(c, (x, y), a, length=0.95, r=0.16, bend=9 * (-1) ** j)
    c.text((3.25, 2.62), STRUT + "water", pos="center")
    c.text((3.25, 4.55), STRUT + "air")
    c.text((3.25, 0.7), STRUT + "air")
    x0, x1 = 7.3, 13.0
    water(c, x0, 0.75, x1, 2.6, skin=False)
    c.path([(x0, 2.6), (x1, 2.6), (x1, 4.8), (x0, 4.8)], closed=True, color=None, fill=tint(FAT, 0.72), layer=FILL)
    for j in range(8):
        surfactant(c, (x0 + 0.36 + 0.71 * j, 2.5), 90, length=1.1, r=0.16, bend=9 * (-1) ** j)
    c.text((10.15, 4.35), STRUT + "oil", pos="center")
    c.text((10.15, 1.5), STRUT + "water", pos="center")
    c.text((3.25, 0.25), STRUT + "the wall of a bubble")
    c.text((10.15, 0.25), STRUT + "a glass with oil on water")
