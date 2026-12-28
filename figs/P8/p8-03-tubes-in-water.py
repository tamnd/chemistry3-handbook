from _p8_03 import EDGE, FILL, GRAIN, GREY, MARK, STRUT, WATER, area, bowl, box, page, tube

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("p8-03-tubes-in-water", size=(FULL, 2.45), kind="drawing",
        alt="Three open glass tubes stand in a dish of water. In the widest the water stands a little higher than outside, in the middle one "
            "twice as high, in the narrowest four times as high, and each surface is a hollow bowl. On the right a tube in a grey liquid: "
            "the liquid stands lower inside, and its surface bulges up.")
def tubes(c):
    page(c, FULL, 2.45)
    y, top = 1.9, 5.7
    box(c, 0.3, 0.75, 8.3, y, WATER, 0.75)
    c.segment((0.3, y), (8.3, y), color=EDGE, width=1.4, layer=FILL)
    for x, r in ((1.9, 0.44), (4.3, 0.22), (6.7, 0.11)):
        h = 0.36 / r
        tube(c, x, 1.15, top, r, 0.13)
        m = bowl(x, y + h, r, 4)
        area(c, [(x - r, 1.15), (x + r, 1.15), *m[::-1]], WATER, 0.6, FILL)
        c.path(m, color=EDGE, width=1.3, layer=MARK)
        if r > 0.4:
            c.text((x + 0.75, y + h), STRUT + "wide", pos="right")
        elif r < 0.2:
            c.text((x + 0.4, y + h - 0.1), STRUT + "narrow", pos="right")
            c.arrow((x + 0.75, y), (x + 0.75, y + h - 0.45), color=GREY, width=0.9, both=True)
            c.label((x + 0.8, y + 1.3), "h", pos="right")
    c.text((4.3, 0.4), STRUT + "water")
    y = 3.3
    box(c, 9.8, 0.75, 13.1, y, GRAIN, 0.45)
    c.segment((9.8, y), (13.1, y), color="ink", width=1.2, layer=FILL)
    x, r, d = 11.45, 0.22, 1.05
    tube(c, x, 1.15, top, r, 0.13)
    m = bowl(x, y - d, r, 140)
    box(c, x - r, 1.15, x + r, y + 0.03, "#FFFFFF", 0.0, FILL)
    area(c, [(x - r, 1.15), (x + r, 1.15), *m[::-1]], GRAIN, 0.45, FILL)
    c.path(m, color="ink", width=1.3, layer=MARK)
    c.text((x, 0.4), STRUT + "mercury, only a picture")
