import math

from _p8 import ATTRACT, EDGE, OIL, OILEDGE, STRUT, WATER, page, tint

from chb.figlib import BACK, FULL, MAIN, figure

COLOURS = "real"
W, O, OW = 41.0, 36.9, 20.6                      # water with its film, oil, oil against water, mN/m
UP = math.acos((W * W + O * O - OW * OW) / (2 * W * O))
DOWN = math.acos((W * W + OW * OW - O * O) / (2 * W * OW))
assert abs(O * math.sin(UP) - OW * math.sin(DOWN)) < 1e-9 and abs(O * math.cos(UP) + OW * math.cos(DOWN) - W) < 1e-9


def arc(x, y, a, angle, side):
    """An arc from (x - a, y) to (x + a, y) that leaves the ends with the angle; side is 1 for up, -1 for down."""
    r = a / math.sin(angle)
    return [(x + r * math.sin(t), y + side * (r * math.cos(t) - r * math.cos(angle)))
            for t in [-angle + 2 * angle * n / 60 for n in range(61)]]


@figure("p8-01-oil-on-water", size=(FULL, 2.8), kind="drawing",
        alt="A lens of oil floats in the surface of water, a little above it and deeper below it. At its right rim three arrows start: "
            "water and air to the right, oil and air to the left and up, oil and water to the left and down.")
def oil_on_water(c):
    page(c, FULL, 2.8)
    y, x, a = 4.1, 5.0, 3.0
    c.path([(0.2, 0.3), (13.2, 0.3), (13.2, y), (0.2, y)], closed=True, color=None, fill=tint(WATER, 0.8), layer=BACK)
    c.segment((0.2, y), (x - a, y), color=EDGE, width=1.4)
    c.segment((x + a, y), (13.2, y), color=EDGE, width=1.4)
    top, low = arc(x, y, a, UP, 1), arc(x, y, a, DOWN, -1)
    c.path([*top, *reversed(low)], closed=True, color=OILEDGE, width=1.4, fill=tint(OIL, 0.4), layer=MAIN)
    p, k = (x + a, y), 0.075
    for size, angle, colour in ((W, 0.0, EDGE), (O, math.pi - UP, OILEDGE), (OW, math.pi + DOWN, ATTRACT)):
        c.arrow(p, (p[0] + k * size * math.cos(angle), p[1] + k * size * math.sin(angle)), color=colour, width=2.0)
    c.text((x + a + 0.2, y + 0.4), STRUT + "water and air, 41.0", pos="right", color=EDGE, gap=2)
    c.text((x + a - 1.6, y + 1.65), STRUT + "oil and air, 36.9", pos="right", color=OILEDGE, gap=2)
    c.text((x + a - 0.3, y - 1.45), STRUT + "oil and water, 20.6", pos="right", color=ATTRACT, gap=2)
    c.text((x, y - 0.3), STRUT + "oil")
    c.text((1.4, 0.8), STRUT + "water")
    c.text((1.2, 6.3), STRUT + "air")
