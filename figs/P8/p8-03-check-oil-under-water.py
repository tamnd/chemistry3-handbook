from _p8_03 import EDGE, GLASS, METAL, OIL, OILEDGE, STRUT, WATER, angle_in, body, box, cap, floor, page, ray

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("p8-03-check-oil-under-water", size=(0.8 * FULL, 2.0), kind="drawing",
        alt="A dish with water. On a plate at its bottom lies a yellow drop of oil. At its left rim an angle marked A lies in the water. At "
            "its right rim an angle marked B lies in the oil.")
def oil_under_water(c):
    page(c, 0.8 * FULL, 2.0)
    y, th, w, x = 1.0, 125, 2.3, 5.4
    c.path([(0.8, 4.6), (0.8, 0.45), (10.0, 0.45), (10.0, 4.6)], color=METAL, width=2.2)
    box(c, 0.83, 0.48, 9.97, 4.1, WATER, 0.82)
    c.segment((0.83, 4.1), (9.97, 4.1), color=EDGE, width=1.2)
    floor(c, 1.6, 9.2, y, GLASS, 0.35)
    body(c, cap(x, y, w, th), OIL, OILEDGE, 0.4, 1.4)
    p, q = (x - w / 2, y), (x + w / 2, y)
    ray(c, p, th, 1.5, color=OILEDGE)
    ray(c, q, 180 - th, 1.5, color=OILEDGE)
    angle_in(c, p, th, "left", 0.6, words="A", gap=0.28, out=True, width=1.3)
    angle_in(c, q, th, "right", 0.6, words="B", gap=0.28, width=1.3)
    c.text((2.3, 3.4), STRUT + "water", color=EDGE)
    c.text((x, 2.75), STRUT + "oil", color=OILEDGE)
