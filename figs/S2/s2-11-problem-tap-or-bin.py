"""S2, Chapter 11, fig:jrn-problem-tap-or-bin. Problem: six things and three places."""

from _s2 import INK, WATER_EDGE, Art, box, page, tube
from _s2_11 import STEEL, STEEL_EDGE, battery, bin_, crate, cup, oil_box, paint, sink, wipe

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-11-problem-tap-or-bin", size=(FULL, 3.3), kind="drawing",
        alt="In the upper row are six things: a glass with a rest of water, a wet wipe, a battery, two hands that are washed under a tap, a closed box "
            "with old oil, and a pot of paint. In the lower row are three places: a sink with its drain, an open bin, and a green crate of the place that "
            "collects things.")
def problem_tap_or_bin(c):
    page(c, FULL, 3.3)
    h = 2.54 * 3.3 - 0.05
    a = Art(c)
    w = (13.35 - 1.25) / 6
    for k in range(6):
        x = 0.05 + k * (w + 0.25)
        a.shape(box(x, 5.6, x + w, h, 0.25), "#FFFFFF", "#C9B99C", 1.2)
        q = Art(c, (x + w / 2, 6.0))
        if k == 0:
            cup(q.sub((0, 0.0), 1.05), 0.3)
        elif k == 1:
            wipe(q.sub((0, 0.35), 1.15))
        elif k == 2:
            battery(q.sub((0, 0.0), 1.15))
        elif k == 3:
            q = q.sub((-0.12, 0.12), 0.9)
            q.shape(tube([(-0.85, 1.75), (-0.1, 1.8), (0.1, 1.72), (0.12, 1.5)], 0.24), STEEL, STEEL_EDGE, 1.1)
            q.stroke([(0.12, 1.42), (0.12, 0.8)], WATER_EDGE, 2.8)
            for s in (-1, 1):
                q.shape(tube([(0.12 + 0.78 * s, 0.02), (0.12 + 0.5 * s, 0.35), (0.12 + 0.14 * s, 0.62)], 0.34, 0.42), "#B97D54", INK, 1.1)
        elif k == 4:
            oil_box(q.sub((0, 0.2), 1.1))
        else:
            paint(q.sub((0, 0.05), 1.0))
    for k, fill in enumerate(("#E4F3FA", "#FFF6E3", "#EAF3E2")):
        x = 0.05 + k * 4.55
        a.shape(box(x, 0.05, x + 4.25, 5.3, 0.3), fill, "#C9B99C", 1.2)
        q = Art(c, (x + 2.1, 0.45))
        if k == 0:
            sink(q.sub((0, 1.7), 1.2))
            q.stroke([(-0.45, 3.9), (0.0, 3.9), (0.0, 3.5)], STEEL_EDGE, 7.0)
        elif k == 1:
            bin_(q.sub((0, 0.15), 1.4))
        else:
            crate(q.sub((0, 0.8), 1.5), 1.25)
