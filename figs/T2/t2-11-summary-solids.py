"""T2, Chapter 11, fig:scd-summary-solids. The chapter in four pictures: seeds, cake, curve and heat."""

from _t2 import BACK, GREY, HEAT, STILL, WATER, page, words
from _t2_01 import graph, rect
from _t2_11 import TRAY, bed, crystal, dot, drop, grains
from chb.figlib import FULL, figure


@figure("t2-11-summary-solids", size=(FULL, 2.6), kind="story",
        alt="Four panels: small seeds that grow into large crystals, grains on a cloth, a curve that falls straight and bends, and "
            "a short blue bar beside a long red one.")
def views(c):
    page(c, FULL, 2.6)
    xs = [1.75 + 3.32 * i for i in range(4)]
    for x, name, say in zip(xs, ("seeds", "cake", "curve", "heat"), ("few seeds, large crystals", "keep it thin", "first the air, then the inside", "squeeze before you heat"), strict=True):
        rect(c, x - 1.5, 1.75, x + 1.5, 5.4, colour=GREY, width=0.7, layer=BACK)
        words(c, x, 5.9, name)
    words(c, xs[0], 1.05, ["few seeds,", "large crystals"], colour="mutedtext")
    words(c, xs[1], 1.05, ["the cake filters:", "keep it thin"], colour="mutedtext")
    words(c, xs[2], 1.05, ["first the air,", "then the inside"], colour="mutedtext")
    words(c, xs[3], 1.05, ["squeeze before", "you heat"], colour="mutedtext")
    x = xs[0]
    for i, (p, q, t) in enumerate(((-1.0, 4.6, 0.3), (-0.95, 3.55, 1.4), (-1.0, 2.5, 2.2))):
        crystal(c, x + p, q, 0.22, t)
        c.arrow((x - 0.72, q), (x - 0.12, q), color=GREY, width=0.9)
        crystal(c, x + 0.65, q, 0.98, t)
    x = xs[1]
    grains(c, bed(x - 1.2, 2.75, x + 1.2, 4.0, 0.2, seed=2), 0.2)
    c.segment((x - 1.25, 2.7), (x + 1.25, 2.7), color=STILL, width=2.8, dash="dotted")
    rect(c, x - 1.22, 2.75, x + 1.22, 4.9, colour=None, fill=WATER, k=0.85, width=0, layer=BACK)
    for s in (-0.7, 0, 0.7):
        drop(c, x + s, 2.2, r=0.1)
    g = graph(c, (xs[2] - 1.15, 2.2, xs[2] + 1.1, 4.8), (0, 14), (0, 0.65), [], [])
    c.path([g(t / 5, TRAY.water(t / 5)) for t in range(69)], color=WATER, width=2.0)
    dot(c, g(6, 0.15), "ink")
    x = xs[3]
    rect(c, x - 0.9, 2.2, x - 0.3, 2.26, colour=WATER, fill=WATER, k=0.3, width=0.8)
    rect(c, x + 0.3, 2.2, x + 0.9, 4.95, colour=HEAT, fill=HEAT, k=0.55, width=1.0)
    words(c, x - 0.6, 2.7, "push", colour=WATER)
    words(c, x - 0.55, 4.6, ["evap-", "orate"], colour=HEAT)
