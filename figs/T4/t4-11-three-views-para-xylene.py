"""T4, Chapter 11, fig:btx-three-views-para-xylene. The tank, the molecules side by side, and the formula."""

from _t4_11 import FULL, GREY, MASS, PARA, RING, f, figure, hexa, page, person, rod, tint, words

H = 2.55


@figure("t4-11-three-views-para-xylene", size=(FULL, H), kind="drawing",
        alt="Three panels. Left two round tanks of a plant with a pipe. Middle slim molecules lie side by side in slanted rows, each a hexagon with a ball at both ends. Right the formula of "
            "para-xylene, a ring with CH3 on top and CH3 at the foot, and C8H10 below it.")
def views(c):
    page(c, FULL, H)
    for k, name in enumerate(("at the plant", "in the crystal", "on paper")):
        x = 0.2 + 4.45 * k
        c.rounded_rect(x, 0.95, x + 4.15, 6.25, 0.12, color=GREY, width=0.8)
        words(c, x + 2.07, 0.5, name)
    c.segment((0.2, 1.5), (4.35, 1.5), width=1.0)
    for x, w, h in ((1.35, 1.7, 2.9), (3.25, 1.35, 2.1)):
        c.polygon([(x - w / 2, 1.5), (x + w / 2, 1.5), (x + w / 2, 1.5 + h), (x - w / 2, 1.5 + h)], fill=tint(MASS, 0.75), color="ink", width=1.1)
        c.polygon([(x - w / 2, 1.5 + h), (x + w / 2, 1.5 + h), (x, 1.5 + h + 0.32)], fill=tint(MASS, 0.5), color="ink", width=1.1)
    c.path([(2.2, 2.2), (2.58, 2.2)], color="ink", width=3)
    person(c, 2.36, 1.5, 0.35)
    words(c, 2.27, 5.6, "para-xylene", colour=MASS)
    for i in range(4):
        for j in range(3):
            rod(c, 5.5 + 0.8 * i + 0.18 * j, 1.95 + 1.38 * j, turn=76, colour=PARA, s=1.15)
    x, y = 11.17, 3.9
    hexa(c, x, y, 0.75, [(90, f("CH3"), "ink"), (270, f("CH3"), "ink")], turn=30, colour=RING, width=1.7)
    c.text((x, 1.5), f("C8H10"), pos="center")
