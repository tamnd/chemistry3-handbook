from _p8_03 import EDGE, GLASS, GREY, MARK, METAL, OIL, OILEDGE, STRUT, area, body, cap, floor, ground, page

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("p8-03-pinned-rim", size=(FULL, 2.0), kind="drawing",
        alt="Left, a drop reaches the place where the floor bends down. A dashed outline is flat, and the full outline is steep, and both have "
            "the same rim. Right, a drop on a level floor stops in front of a spot of grease, again with a flat dashed outline and a steep "
            "full one.")
def pinned(c):
    page(c, FULL, 2.0)
    y = 1.3
    # an edge of the floor
    e = 5.0
    ground(c, [(0.2, y), (e, y), (6.3, y - 0.9)], 0.15, GLASS, METAL, 0.6, width=1.4)
    body(c, cap(e - 1.6, y, 3.2, 100), width=1.6)
    c.path(cap(e - 1.6, y, 3.2, 50), color=EDGE, width=1.1, dash="dashed", layer=MARK)
    c.text((e + 0.3, y + 1.3), STRUT + "first steeper,", pos="right", color=GREY)
    c.text((e + 0.3, y + 0.85), STRUT + "then over", pos="right", color=GREY)
    c.text((2.2, 0.62), STRUT + "an edge")
    # a greasy spot
    x0, x1, e = 7.6, 13.2, 11.4
    floor(c, x0, x1, y, GLASS, 0.4)
    area(c, [(e, y), (e + 1.2, y), (e + 1.15, y + 0.09), (e + 0.05, y + 0.09)], OIL, 0.0, MARK)
    c.segment((e, y + 0.045), (e + 1.2, y + 0.045), color=OILEDGE, width=2.6, layer=MARK)
    body(c, cap(e - 1.6, y, 3.2, 75), width=1.6)
    c.path(cap(e - 1.6, y, 3.2, 35), color=EDGE, width=1.1, dash="dashed", layer=MARK)
    c.text((e + 0.6, y + 0.45), STRUT + "grease", color=OILEDGE)
    c.text((9.8, 0.4), STRUT + "a spot")
