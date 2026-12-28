"""T2, Chapter 9, fig:dst-history-mccabe-thiele. A drawing table of the 1920s with squared paper, a ruler and a pencil."""

import math

from _t2_09 import FULL, GREY, MARK, OUR, page, tint, vapour

from chb.figlib import figure

WOOD = "#8A5A2B"


@figure("t2-09-history-mccabe-thiele", size=(FULL, 3.4), kind="story",
        alt="A drawing board seen from above. On it lies a sheet of squared paper with a curve, a diagonal and steps. A wooden ruler and "
            "a pencil lie beside it, and an inkpot stands at the edge.")
def views(c):
    page(c, FULL, 3.4)
    c.polygon([(0.5, 0.5), (12.96, 0.5), (12.96, 8.15), (0.5, 8.15)], fill=tint(WOOD, 0.62), color=WOOD, width=1.4)
    for k in range(9):
        y = 1.1 + 0.85 * k
        c.path([(0.6 + 0.25 * i, y + 0.05 * math.sin(0.5 * i + k)) for i in range(50)], color=tint(WOOD, 0.42), width=0.6)
    t = math.radians(-4)
    x0, y0, side = 2.6, 1.55, 6.0

    def at(u, v):
        a, b = side * u, side * v
        return x0 + a * math.cos(t) - b * math.sin(t), y0 + a * math.sin(t) + b * math.cos(t)

    c.polygon([at(-0.09, -0.09), at(1.09, -0.09), at(1.09, 1.07), at(-0.09, 1.07)], fill="#FFFDF5", color=GREY, width=0.8, layer=MARK)
    for i in range(21):
        kw = {"color": "#9CC3D5", "width": 0.7 if i % 5 == 0 else 0.35, "layer": MARK}
        c.segment(at(i / 20, 0), at(i / 20, 1), **kw)
        c.segment(at(0, i / 20), at(1, i / 20), **kw)
    c.path([at(0, 1), at(0, 0), at(1, 0)], color="ink", width=1.1, layer=MARK)
    c.path([at(0, 0), at(1, 1)], color="ink", width=0.8, layer=MARK)
    c.path([at(i / 60, vapour(i / 60)) for i in range(61)], color="ink", width=1.4, layer=MARK)
    c.path([at(OUR.xd, OUR.xd), at(*OUR.meet), at(OUR.xb, OUR.xb)], color="ink", width=1.0, layer=MARK)
    c.path([at(*p) for p in OUR.path()], color="ink", width=0.9, layer=MARK)
    k = math.radians(48)                                            # the ruler
    p, u, n = (9.1, 1.0), (math.cos(k), math.sin(k)), (-math.sin(k), math.cos(k))
    q = lambda a, b: (p[0] + a * u[0] + b * n[0], p[1] + a * u[1] + b * n[1])                      # noqa: E731
    c.polygon([q(0, 0), q(4.6, 0), q(4.6, 0.55), q(0, 0.55)], fill="#E9CF94", color=WOOD, width=1.0, layer=MARK)
    for i in range(45):
        c.segment(q(0.1 + 0.1 * i, 0.55), q(0.1 + 0.1 * i, 0.55 - (0.22 if i % 5 == 0 else 0.12)), color="ink", width=0.4, layer=MARK)
    p, k = (9.6, 6.9), math.radians(-14)                            # the pencil
    u, n = (math.cos(k), math.sin(k)), (-math.sin(k), math.cos(k))
    c.polygon([q(0.45, -0.09), q(2.9, -0.09), q(2.9, 0.09), q(0.45, 0.09)], fill="#2F6B4F", color="ink", width=0.7, layer=MARK)
    c.polygon([q(0, 0), q(0.45, -0.09), q(0.45, 0.09)], fill="#E9CF94", color="ink", width=0.7, layer=MARK)
    c.polygon([q(0, 0), q(0.13, -0.026), q(0.13, 0.026)], fill="ink", color="ink", width=0.5, layer=MARK)
    c.circle((1.45, 7.2), 0.42, fill="#22303F", color="ink", width=1.2, layer=MARK)
    c.circle((1.45, 7.2), 0.2, fill="#0E1620", color="#5E7387", width=1.0, layer=MARK)
