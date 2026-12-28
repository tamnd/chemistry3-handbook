from _p8_03 import EDGE, GLASS, GREY, MARK, METAL, PULL, STRUT, WATER, box, cos, page, sin, tint

from chb.figlib import FILL, FULL, MAIN, figure

COLOURS = "real"


@figure("p8-03-drop-on-a-window", size=(0.95 * FULL, 2.7), kind="drawing",
        alt="A vertical pane of glass from the side with one drop on it. The drop is thin above and fat below. The angle inside the water is "
            "30 degrees at the upper rim and 60 degrees at the lower rim. An arrow shows the weight.")
def window(c):
    page(c, 0.95 * FULL, 2.7)
    x, top, w = 4.6, 6.1, 5.0
    box(c, x - 0.6, 0.35, x, 6.6, GLASS, 0.6)
    c.segment((x, 0.35), (x, 6.6), color=METAL, width=1.4)
    a, b = 2.6, 2.7
    p0, p3 = (0, 0), (0, w)
    p1, p2 = (a * sin(30), a * cos(30)), (b * sin(60), w - b * cos(60))
    pts = []
    for i in range(61):
        t = i / 60
        k = ((1 - t) ** 3, 3 * t * (1 - t) ** 2, 3 * t * t * (1 - t), t ** 3)
        n, s = (sum(q * p[j] for q, p in zip(k, (p0, p1, p2, p3), strict=True)) for j in (0, 1))
        pts.append((x + n, top - s))
    c.path(pts, closed=True, color=None, fill=tint(WATER, 0.75), layer=FILL)
    c.path(pts, color=EDGE, width=1.8, layer=MAIN)
    up, low = (x, top), (x, top - w)
    c.arc(up, 1.25, 270, 300, color="ink", width=1.0)
    c.arc(low, 0.75, 30, 90, color="ink", width=1.0)
    c.segment(up, (x + 2.6 * sin(30), top - 2.6 * cos(30)), color=GREY, width=0.7, dash="dashed", layer=MARK)
    c.segment(low, (x + 2.2 * sin(60), top - w + 2.2 * cos(60)), color=GREY, width=0.7, dash="dashed", layer=MARK)
    c.text((x + 0.42, top - 1.62), STRUT + "30°")
    c.text((x + 0.62, top - w + 1.0), STRUT + "60°")
    c.text((x + 1.75, top - 0.2), STRUT + "upper rim: flat, it holds the drop up", pos="right")
    c.text((x + 1.75, top - w - 0.15), STRUT + "lower rim: steep", pos="right")
    c.arrow((x + 1.0, 3.45), (x + 1.0, 2.35), color=PULL, width=1.8)
    c.text((x + 2.45, 2.9), STRUT + "its weight pulls it down", pos="right", color=PULL)
    c.text((x - 0.8, 3.6), STRUT + "glass", pos="left")
