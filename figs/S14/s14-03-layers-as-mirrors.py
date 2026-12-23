"""S14, Chapter 3, fig:brg-layers-as-mirrors. One beam, three layers, and a weak reflection from each."""

import math

from _s14_03 import RAY, STRUT, along, layer, page, tint

from chb.figlib import FULL, figure

A = 26.0


@figure("s14-03-layers-as-mirrors", size=(FULL, 2.45), kind="crystal",
        alt="Three flat layers of small red and large blue balls. A violet beam comes from the upper left and goes through all three layers. At each layer a thin ray leaves to the upper right, at the same angle to the layer as the beam. The angle has the name theta on both sides.")
def layers_as_mirrors(c):
    page(c, FULL, 2.45)
    ys, x = (3.3, 2.2, 1.1), 4.2
    for y in ys:
        layer(c, 0.6, 12.9, y, step=0.56, first=y != 2.2)
    start = along((x, ys[0]), 180 - A, 4.1)
    hits = [(x + (ys[0] - y) / math.tan(math.radians(A)), y) for y in ys]
    c.segment(start, along(hits[2], -A, 1.4), color=RAY, width=2.4)
    c.arrow(start, along(start, -A, 1.6), color=RAY, width=2.4)
    for k, p in enumerate(hits):
        c.arrow(p, along(p, A, (5.9 - p[1]) / math.sin(math.radians(A))), color=tint(RAY, 0.25), width=1.0)
    p = hits[0]
    c.angle(p, along(p, 180 - A, 1), along(p, 180, 1), r=34, label=r"\theta")
    c.angle(p, along(p, 0, 1), along(p, A, 1), r=34, label=r"\theta")
    c.text((1.9, 5.65), STRUT + "beam", color=RAY)
    for k, y in enumerate(ys):
        c.text((0.42, y), STRUT + str(k + 1), pos="left", gap=0)
