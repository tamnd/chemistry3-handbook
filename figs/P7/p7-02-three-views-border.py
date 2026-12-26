"""P7, Chapter 2, fig:sit-three-views-border. The border of zinc and water: what you see, the particles, the symbols."""

from _p7 import CATION, STRUT, WATER, ZINC, electron, page, plate, tint, liquid, vessel

from chb.figlib import BACK, FULL, MARK, figure

COLOURS = "real"


@figure("p7-02-three-views-border", size=(FULL, 2.45), kind="three-views",
        alt="Left: a grey strip in a glass of clear water. Middle: a wall of grey zinc atoms with six electrons in its skin and three "
            "zinc ions with two plus charges in the water close to it. Right: the inner potential is low and flat in the metal, rises "
            "at the border by the step delta phi, and is flat in the water.")
def three(c):
    page(c, FULL, 2.45)
    y0, y1 = 0.95, 5.3
    # you see
    liquid(c, 0.5, y0, 3.6, 4.3)
    plate(c, 1.75, y0 + 0.4, 2.3, 5.7, ZINC)
    vessel(c, 0.5, y0, 3.6, 5.1)
    c.text((2.05, 0.6), STRUT + "you see")
    # the particles
    r, step = 0.32, 0.725
    c.path([(6.55, y0), (8.6, y0), (8.6, y1), (6.55, y1)], closed=True, color=None, fill=tint(WATER, 0.88), layer=BACK)
    for k in range(6):
        for j in range(3):
            c.circle((4.9 + 0.66 * j, y0 + r + step * k), r, width=0.5, fill=tint(ZINC, 0.35), layer=BACK)
    for k in range(6):
        electron(c, 6.36, y0 + r + step * k + 0.2, 0.12)
    for k in range(3):
        y = y0 + r + 0.36 + 2 * step * k
        c.circle((7.05, y), 0.34, color=CATION, width=0.9, fill=tint(CATION, 0.85), layer=MARK)
        c.label((7.05, y), "2+", pos="center", color=CATION)
    c.label((7.5, y0 + r + 0.36 + 2 * step), r"\mathrm{Zn^{2+}}", pos="right")
    c.text((6.6, 0.6), STRUT + "the particles")
    # the symbols
    x0, xb, x1 = 9.6, 11.2, 13.1
    c.path([(x0, y0), (xb, y0), (xb, y1), (x0, y1)], closed=True, color=None, fill=tint(ZINC, 0.62), layer=BACK)
    c.path([(xb, y0), (x1, y0), (x1, y1), (xb, y1)], closed=True, color=None, fill=tint(WATER, 0.88), layer=BACK)
    c.path([(x0, 1.9), (xb - 0.03, 1.9), (xb + 0.12, 3.9), (x1, 3.9)], color="accent", width=1.6)
    c.arrow((x0, y0), (x0, y1 + 0.3), width=0.5)
    c.label((x0 - 0.05, y1 + 0.1), r"\varphi", pos="left")
    c.helper((xb, 1.9), (12.3, 1.9))
    c.arrow((12.1, 1.9), (12.1, 3.9), width=0.9, both=True)
    c.label((12.15, 2.9), r"\Delta\varphi", pos="right")
    c.text((10.4, y1 - 0.4), STRUT + "metal")
    c.text((12.15, y1 - 0.4), STRUT + "water")
    c.text((11.35, 0.6), STRUT + "the symbols")
