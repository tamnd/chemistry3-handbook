from _p8_03 import EDGE, GREY, MAIN, MARK, STRUT, WATER, area, cos, math, page, rad, sin, tint

from chb.figlib import FULL, figure

COLOURS = "real"
COAT = "#7A5410"


@figure("p8-03-coat-of-cloth", size=(FULL, 2.4), kind="drawing",
        alt="Five round threads of a cloth, cut across, with a brown coat. Water lies on them and bulges a little into each gap, where its "
            "surface ends at the coat. Below the cloth dashed arrows go up through the gaps, and they are named vapour.")
def cloth(c):
    page(c, FULL, 2.4)
    y, r, step, th, low = 2.8, 0.66, 2.3, 110, -20       # the rim lies 20° below the middle of the thread
    xs = [2.1 + i * step for i in range(5)]
    down = th - 90 - low                                 # how steep the surface leaves the thread
    gaps = []
    for a, b in zip(xs, xs[1:], strict=False):
        p, q = a + r * cos(low), b - r * cos(low)
        big, m, h = (q - p) / 2 / sin(down), (p + q) / 2, y + r * sin(low)
        gaps.append([(m + big * math.sin(rad(t)), h + big * cos(down) - big * math.cos(rad(t))) for t in range(-down, down + 1, 2)])
    area(c, [(xs[0], y), *[pt for g in gaps for pt in g], (xs[-1], y), (xs[-1], 5.5), (xs[0], 5.5)], WATER, 0.72)
    for g in gaps:
        c.path(g, color=EDGE, width=1.8, layer=MARK)
    for x in xs:
        c.circle((x, y), r, color=COAT, width=3.4, fill=tint(GREY, 0.8), layer=MAIN)
    c.text((xs[2], y), STRUT + "thread")
    c.text((6.7, 4.5), STRUT + "rain water", color=EDGE)
    for a, b in zip(xs, xs[1:], strict=False):
        c.arrow(((a + b) / 2, 0.95), ((a + b) / 2, 2.15), color=GREY, width=1.1, dash="dashed")
    c.text((6.7, 0.5), STRUT + "vapour from the skin", color=GREY)
    c.text((0.35, 1.3), STRUT + "waxy coat", pos="right", color=COAT)
    c.segment((1.3, 1.55), (xs[0] - 0.42, y - 0.62), color=GREY, width=0.6)
