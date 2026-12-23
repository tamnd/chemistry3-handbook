"""E1, Chapter 9, fig:scl-splash. Two reasons for goggles and gloves, and why a second product is never the answer."""

from _e1 import page
from _e1_09 import BAD
from _e1_09b import basin, bend, frame, full, hairs, pipe

from chb.figlib import FILL, FULL, figure, tint


@figure("e1-09-why-the-lid-stays-shut", size=(FULL, 2.15), kind="drawing",
        alt="Three frames of a blocked drain in section. One: the pipe gets hot. Two: drops spring back out of the basin. Three: the first "
            "product still stands in the bend when somebody thinks of a second one, with a red bar across the drain.")
def splash(c):
    page(c, FULL, 2.15)
    w, g = 4.3, 0.25
    for k, t in enumerate(("it gets hot", "it springs back", "it is still there")):
        x0 = 0.05 + k * (w + g)
        frame(c, x0, 0.1, w, 4.7, t, k + 1)
        x, y = x0 + 1.45, 2.75
        pts, low = bend(x, y, 0.6, 1.2, 0.9)
        wet = full(pts, low, x, 0.6, 0.2)
        pipe(c, pts, 0.55, wet)
        basin(c, x, y, 2.4, 0.8, 0.55)
        c.path([(x, y - 0.05), *wet[1:]], color=tint(BAD, 0.6), width=28.35 * 0.43, layer=FILL)
        hairs(c, (x, low + 0.35), 0.42, 6, 0.5)
        if k == 0:
            for u in (-0.95, 0.0, 0.95):
                c.path([(x + 0.55 + u + 0.09 * s, 0.28 + 0.09 * j) for j, s in enumerate((0, 1, 0, -1, 0))], color=BAD, width=1.3)
            for u in (-0.3, 0.3):
                c.path([(x + u + 0.1 * s, y + 0.25 + 0.2 * j) for j, s in enumerate((0, 1, 0, -1, 0, 1, 0))], color=BAD, width=1.3)
        elif k == 1:
            for u, v in ((-0.75, 1.25), (-0.35, 1.7), (0.1, 1.45), (0.5, 1.75), (0.85, 1.2)):
                c.segment((x + 0.25 * u, y + 0.25), (x + 0.85 * u, y + 0.85 * v), color=BAD, width=0.7, dash="dashed")
                c.circle((x + u, y + v), 0.09, color=BAD, width=0.8, fill=tint(BAD, 0.6))
        else:
            c.segment((x - 0.75, y + 0.35), (x + 0.75, y + 0.35), color=BAD, width=4)
            c.text((x + 0.2, y + 1.55), "no second product", color=BAD)
