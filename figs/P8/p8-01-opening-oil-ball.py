from _p8 import GLASS, OIL, OILEDGE, STRUT, WATER, page, shaded, tint

from chb.figlib import BACK, FULL, figure

COLOURS = "real"


@figure("p8-01-opening-oil-ball", size=(FULL, 2.9), kind="drawing",
        alt="A glass box filled to near the top with a clear liquid. In the middle, away from all walls, floats a yellow ball of "
            "olive oil. Two short lines say olive oil and a liquid of the same density.")
def oil_ball(c):
    page(c, FULL, 2.9)
    x0, x1, y0, y1, dx, dy = 2.2, 8.4, 0.35, 5.9, 1.5, 0.95
    top = 5.2
    c.path([(x0, y0), (x1, y0), (x1 + dx, y0 + dy), (x1 + dx, top + dy), (x0 + dx, top + dy), (x0, top)], closed=True, color=None,
           fill=tint(WATER, 0.9), layer=BACK)
    c.path([(x0, top), (x1, top), (x1 + dx, top + dy), (x0 + dx, top + dy)], closed=True, color=WATER, width=0.7,
           fill=tint(WATER, 0.8), layer=BACK)
    for p, q in (((x0, y0), (x0 + dx, y0 + dy)), ((x0 + dx, y0 + dy), (x1 + dx, y0 + dy)), ((x0 + dx, y0 + dy), (x0 + dx, y1 + dy))):
        c.segment(p, q, color=GLASS, width=0.6, layer=BACK)
    shaded(c, 6.0, 3.1, 1.25, OIL, OILEDGE)
    for p, q in (((x0, y1), (x0 + dx, y1 + dy)), ((x0 + dx, y1 + dy), (x1 + dx, y1 + dy)), ((x1 + dx, y1 + dy), (x1 + dx, y0 + dy)),
                 ((x1 + dx, y0 + dy), (x1, y0)), ((x1, y1), (x1 + dx, y1 + dy)), ((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)),
                 ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))):
        c.segment(p, q, color=GLASS, width=1.2)
    c.segment((7.3, 3.3), (10.3, 3.9), color="muted", width=0.5)
    c.text((10.3, 3.9), STRUT + "olive oil", pos="right", gap=2)
    c.segment((7.7, 1.5), (10.3, 1.9), color="muted", width=0.5)
    c.text((10.3, 2.1), STRUT + "a liquid of the", pos="right", gap=2)
    c.text((10.3, 1.65), STRUT + "same density", pos="right", gap=2)
