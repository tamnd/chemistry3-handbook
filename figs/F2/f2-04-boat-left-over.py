"""F2, Chapter 4, fig:wei-boat-left-over. A boat with powder, the pour, and the boat again with the grains that stayed."""

import math

from _f2_04 import PUSH, SOLID, boat, grains, heap, scale, tint

from chb.figlib import FULL, figure


@figure("f2-04-boat-left-over", size=(FULL, 2.05), panels=3, kind="drawing",
        alt="Three pictures. A: a boat with a heap of powder on a scale that shows 5.02 grams. B: the tilted boat lets the powder slide into a flask. "
            "C: the boat is back on the scale with a few grains in it, and the scale shows 0.06 grams.")
def boat_left_over(a, b, d):
    for c in (a, b, d):
        c.view(-2.3, 2.3, -0.1, 3.9)
    top = scale(a, 0, 0, "5.02 g", w=3.6, h=0.95)
    boat(a, 0, top, 1.9, 0.38)
    heap(a, 0, top + 0.03, 1.3)
    top = scale(d, 0, 0, "0.06 g", w=3.6, h=0.95, colour=PUSH)
    boat(d, 0, top, 1.9, 0.38)
    grains(d, [(-0.42, top + 0.05), (-0.1, top + 0.05), (0.02, top + 0.05), (0.33, top + 0.05), (0.72, top + 0.17)])
    shape = [(-0.45, 2.3), (-0.45, 1.75), (-1.15, 0.12), (-1.05, 0), (1.05, 0), (1.15, 0.12), (0.45, 1.75), (0.45, 2.3)]
    b.path(shape, width=1.0)
    b.path([(-0.75, 0), (-0.35, 0.2), (0, 0.27), (0.4, 0.18), (0.8, 0)], closed=True, fill=tint(SOLID, 0.5), color=SOLID, width=0.6)
    t = math.radians(38)
    pts = [(0.0, 0.0), (0.32, -0.32), (1.55, -0.32), (1.87, 0.0)]
    b.path([(0.12 + u * math.cos(t) - v * math.sin(t), 2.95 + u * math.sin(t) + v * math.cos(t)) for u, v in pts], width=1.0)
    grains(b, [(0.05, 2.75), (0.0, 2.45), (0.1, 2.1), (-0.05, 1.7), (0.06, 1.25), (-0.02, 0.8), (0.55, 3.13), (0.8, 3.33), (0.98, 3.42)])
    for c, cap in ((a, "boat and powder"), (b, "into the flask"), (d, "the boat again")):
        c.caption = cap
