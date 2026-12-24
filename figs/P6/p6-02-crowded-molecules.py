"""P6, Chapter 2, fig:bol-crowded. A molecule with room around it, and one with neighbours."""

from _p6_02 import ENERGY, FULL, GREY, MARK, WAY, box, math, page, tint, words

from chb.figlib import figure


@figure("p6-02-crowded-molecules", size=(FULL, 2.8), kind="drawing",
        alt="On the left one molecule in a wide empty box, and beside it one ladder with sharp levels. On the "
            "right a molecule with six close neighbours, and beside it a ladder whose levels are drawn three times "
            "at shifted heights, for three positions of the neighbours.")
def f(c):
    page(c, FULL, 2.8)
    box(c, 0.3, 1.3, 3.7, 5.6)
    c.circle((2.0, 3.45), 0.36, color=WAY, width=0.9, fill=WAY)
    for e in (0, 1, 2, 3):
        c.segment((4.35, 1.7 + 1.1 * e), (6.1, 1.7 + 1.1 * e), width=1.2)
    words(c, 3.2, 0.6, "one ladder")
    box(c, 7.2, 1.3, 10.6, 5.6)
    c.circle((8.9, 3.45), 0.36, color=WAY, width=0.9, fill=WAY)
    for i, (d, r) in enumerate(((10, 0.86), (70, 1.0), (128, 0.82), (190, 0.95), (250, 0.84), (312, 1.02))):
        t = math.radians(d)
        p = (8.9 + r * math.cos(t), 3.45 + r * math.sin(t))
        c.circle(p, 0.36, color=GREY, width=0.9, fill=tint(GREY, 0.8), layer=MARK)
    shifts = (("solid", "ink", (0, 0, 0, 0)), ("dashed", ENERGY, (0.28, 0.2, 0.33, 0.14)), ("dotted", WAY, (-0.17, 0.4, -0.2, 0.36)))
    for dash, color, up in shifts:
        for e in (0, 1, 2, 3):
            c.segment((11.15, 1.7 + 1.1 * e + up[e]), (13.0, 1.7 + 1.1 * e + up[e]), width=1.1, dash=dash, color=color)
    words(c, 10.1, 0.6, "a ladder for each place of the neighbours")
