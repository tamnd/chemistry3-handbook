from _p8_03 import FILL, GRAIN, GREY, MARK, STRUT, area, bowl, box, page, tube

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("p8-03-problem-mercury", size=(0.6 * FULL, 2.4), kind="drawing",
        alt="A glass tube stands in mercury. Inside, the surface bulges up and lies lower than the level outside by the depth d. The angle of "
            "140 degrees is marked inside the liquid at the wall.")
def mercury(c):
    page(c, 0.6 * FULL, 2.4)
    y, x, r, d = 4.2, 3.6, 0.75, 1.5
    box(c, 0.4, 0.75, 7.0, y, GRAIN, 0.45)
    c.segment((0.4, y), (7.0, y), color="ink", width=1.3, layer=FILL)
    tube(c, x, 1.3, 5.8, r, 0.2)
    m = bowl(x, y - d, r, 140)
    box(c, x - r, 1.3, x + r, y + 0.04, "#FFFFFF", 0.0, FILL)
    area(c, [(x - r, 1.3), (x + r, 1.3), *m[::-1]], GRAIN, 0.45, FILL)
    c.path(m, color="ink", width=1.6, layer=MARK)
    c.arc((x + r, y - d), 0.4, 130, 270, color="ink", width=1.0, layer=MARK)
    c.text((x - 0.12, y - d - 0.45), STRUT + "140°")
    c.arrow((5.4, y - d), (5.4, y), color="ink", width=1.0, both=True)
    c.segment((x + r + 0.25, y - d), (5.6, y - d), color=GREY, width=0.7, dash="dashed")
    c.label((5.5, y - d / 2), "d", pos="right")
    c.text((1.5, 1.2), STRUT + "mercury")
    c.text((1.5, 4.9), STRUT + "air", color=GREY)
    c.text((x, 0.35), STRUT + "glass tube")
