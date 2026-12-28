import math

from _p8 import ATTRACT, GREY, METAL, REPEL, STRUT, WATER, page, tint

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as ph


@figure("p8-01-error-skin", size=(FULL, 2.9), kind="drawing",
        alt="Left, a small balloon with a thick wall becomes a larger one with a thinner wall. Below, a soap film in a frame becomes "
            "twice as large. Right, a graph of the pull against the area: the line of the rubber rises, the line of the film stays "
            "level.")
def skin(c):
    page(c, FULL, 2.9)
    r = 0.75
    for x, q, w in ((1.4, r, 5.0), (4.7, r * math.sqrt(2), 2.5)):
        c.circle((x, 5.5), q, color=REPEL, width=w, fill=tint(REPEL, 0.9))
    c.arrow((2.55, 5.5), (3.25, 5.5), color=GREY, width=1.0)
    c.text((3.0, 3.85), STRUT + "rubber: gets thin")
    for x, h in ((0.75, 0.75), (4.05, 1.5)):
        top = 3.1
        c.path([(x, top), (x + 1.3, top), (x + 1.3, top - h), (x, top - h)], closed=True, color=None, fill=tint(WATER, 0.75), layer=BACK)
        c.path([(x, 1.3), (x, top), (x + 1.3, top), (x + 1.3, 1.3)], color=METAL, width=1.8)
        c.segment((x - 0.15, top - h), (x + 1.45, top - h), color="ink", width=2.0)
    c.arrow((2.55, 2.4), (3.25, 2.4), color=GREY, width=1.0)
    c.text((3.0, 0.7), STRUT + "film: new surface from its inside")
    f = ph.Frame(c, (1, 2.1), (0, 1), box=(8.0, 1.5, 12.3, 6.0))
    f.axes("", "", xticks=[1, 2], xticklabels=["1", "2"], yticks=[], over=0.15, grid=False)
    xs = [1 + n / 40 for n in range(41)]
    f.curve((xs, [0.3 + 0.55 * (x - 1) ** 0.8 for x in xs]), color=REPEL, width=1.8, dash="dashed")
    f.curve((xs, [0.3 for _ in xs]), color=ATTRACT, width=1.8)
    c.text(f(1.64, 0.86), STRUT + "rubber, a sketch", pos="left", color=REPEL, gap=2)
    c.text(f(1.5, 0.27), STRUT + "film", pos="below", color=ATTRACT, gap=2)
    c.text((10.1, 0.65), STRUT + "area, first area = 1")
    c.text((8.15, 6.35), STRUT + "pull along the edge", pos="right", gap=0)
