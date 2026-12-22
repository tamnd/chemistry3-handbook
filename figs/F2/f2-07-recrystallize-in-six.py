"""F2, Chapter 7, fig:cry-in-six. The six steps of a recrystallization from water."""

import importlib

from _f2_05 import tilted
from _f2_06 import heat, plate
from _f2_07 import DEEP, STEEL, dots, falling, flask, funnel, heap, plate_funnel
from _f2_07_clean import DIRT, PRODUCT, conical, crystals, inner, lid, plate_crystal, steam

from chb.figlib import FULL, figure

_ice, _hot = importlib.import_module("f2-07-fast-and-slow"), importlib.import_module("f2-07-hot-filtration")
WARM = heat(0.75, 0.7)


def dirt(c, y, n=7):
    dots(c, lambda u, v: True, (-2.4, 2.4, y + 0.15, y + 0.5), n, 0.12, 5, DIRT, 0.5)


def few(c, y):
    for p, s, t in (((-1.6, 0.36), 1.05, 3), ((1.45, 0.34), 1.1, -2), ((0.0, 0.9), 1.0, 12), ((-1.9, 1.05), 0.7, 40), ((1.9, 1.05), 0.65, -38)):
        plate_crystal(c, (p[0], p[1] + y), s, t)


@figure("f2-07-recrystallize-in-six", size=(FULL, 3.6), panels=6, cols=3, kind="apparatus",
        alt="Six pictures. 1: raw solid with dark grains in a flask on a hot plate, with a little liquid. 2: hot water is poured in, the solid is gone, and only the dark grains lie on the ground. "
            "3: the hot liquid runs through a paper in a funnel without a stem, and the dark grains stay on the paper. 4: the flask stands on the bench under a watch glass, and crystals grow. "
            "5: the flask stands in ice, with more crystals. 6: a suction filter with a layer of crystals on its plate.")
def six(a, b, c, d, e, f):
    for k in (a, b, c, d, e, f):
        k.view(-10.2, 10.2, -3.0, 14.2)
        k.segment((-9.4, -2.75), (9.4, -2.75), color=STEEL, width=2.4)
    for k in (a, b):
        plate(k, 0, 0.0, w=9.0, h=2.6)
    conical(a, (0, 0.05), level=1.5, fill=WARM)
    heap(a, 0, 0.15, 4.6, 1.35, colour=PRODUCT)
    dirt(a, 0.15)
    conical(b, (0, 0.05), level=4.0, fill=WARM)
    dirt(b, 0.05)
    tilted(b, (0.9, 11.3), 74, w=3.2, h=3.7)
    for z in (10.6, 9.2, 7.6, 6.0):
        falling(b, (0.35, z), 0.2)
    steam(b, (-2.6, 9.6), 1.2, 2.2, 2)
    base = -2.6
    conical(c, (0, base), level=2.0, fill=WARM)
    up = (0, 7.1)
    _hot.filled(c, up, 3.4, fill=WARM)
    funnel(c, up, stem=0.15, layers=False)
    dots(c, lambda u, v: abs(u) < (v - 7.75) * 0.5, (-1.0, 1.0, 7.8, 9.2), 7, 0.12, 5, DIRT, 0.4)
    for z in (5.4, 3.8, 2.2, 0.6):
        falling(c, (0.1, z), 0.2)
    steam(c, (0, 11.2), 2.6, 1.9)
    conical(d, (0, base), level=4.0)
    few(d, base)
    lid(d, (0, base + 10.5))
    _ice.bath(e, (0, base + 0.05))
    conical(e, (0, base + 0.7), level=4.0)
    few(e, base + 0.7)
    crystals(e, lambda u, v: abs(u) < inner(6.4, 10.5, 1.15, v - base - 0.7) - 0.5, (-2.4, 2.4, base + 2.2, base + 3.3), 9, 0.42, 8, 50)
    lid(e, (0, base + 11.2))
    plate_funnel(f, (0, 6.2), stem=4.0, h=3.0, cake=0.0)
    for k in range(9):
        plate_crystal(f, (-2.2 + 0.55 * k, 6.2 + 1.4 + 0.42 + 0.22 * (k % 2)), 0.45, 25 * (-1) ** k)
    flask(f, (0, base), h=8.8, level=2.4, fill=DEEP)
