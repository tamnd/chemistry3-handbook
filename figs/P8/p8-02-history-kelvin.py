import random

from _p8 import ATTRACT, EDGE, GLASS, GREY, STRUT, WATER, page, tint
from _p8_curve import arc

from chb.figlib import BACK, FILL, FULL, MARK, figure

COLOURS = "real"


@figure("p8-02-history-kelvin", size=(FULL, 3.2), kind="story",
        alt="A closed box with water at the bottom. A thin glass tube stands in the water, and the water in it has climbed to the "
            "height h and ends in a hollow face. The dots of the vapour are close together above the pond and far apart at the top.")
def tube(c):
    page(c, FULL, 3.2)
    x0, x1, y0, y1 = 0.5, 7.5, 0.7, 7.5
    pond, top, x, w = 2.1, 5.9, 3.3, 0.24
    c.polygon([(x0, y0), (x1, y0), (x1, pond), (x0, pond)], color=None, fill=tint(WATER, 0.6), layer=BACK)
    c.segment((x0, pond), (x1, pond), color=EDGE, width=1.8)
    c.rounded_rect(x0, y0, x1, y1, 0.05, color="ink", width=1.8)
    rnd = random.Random(11)
    n = 0
    while n < 95:
        p, q = rnd.uniform(x0 + 0.15, x1 - 0.15), rnd.uniform(pond + 0.12, y1 - 0.12)
        if rnd.random() < 0.94 ** (10 * (q - pond)) and abs(p - x) > w + 0.2 and not (4.0 < p < 5.35 and 3.6 < q < 4.4):
            c.circle((p, q), 0.055, color=None, fill=tint(WATER, 0.2), layer=FILL)
            n += 1
    c.path([(x - w, 1.2), *[(p, q) for p, q in arc(x, top + w, w, 180, 360)], (x + w, 1.2)], closed=True, color=None, fill=tint(WATER, 0.45), layer=FILL)
    c.path(arc(x, top + w, w, 180, 360), color=EDGE, width=1.8, layer=MARK)
    for k in (-1, 1):
        c.segment((x + k * (w + 0.05), 1.2), (x + k * (w + 0.05), 6.9), color=GLASS, width=2.4)
    c.arrow((4.3, pond), (4.3, top), color=ATTRACT, width=1.3, both=True, layer=MARK)
    c.text((4.45, 4.0), "$h$", pos="right", gap=3, color=ATTRACT)
    for y, a, b, at in ((6.6, "high up: the vapour is thin,", "and the hollow face needs less", (3.6, top + 0.15)), (3.0, "at the pond: the vapour is dense,", "and the flat face needs more", (6.6, pond + 0.05))):
        c.segment(at, (8.1, y), color="muted", width=0.5, layer=MARK)
        c.text((8.1, y), STRUT + a, pos="right", gap=3)
        c.text((8.1, y - 0.45), STRUT + b, pos="right", gap=3, color=GREY)
