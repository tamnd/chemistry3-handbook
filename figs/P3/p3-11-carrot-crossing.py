"""P3, Chapter 11, fig:osm-carrot. Change of mass of a stick of carrot against the strength of the sugar water. Invented numbers."""

from _p3_11 import SUGAR, WATER, dot, graph, page, rect, tint, words

from chb.figlib import WIDE, figure

POINTS = [(0, 12), (50, 7), (100, 2), (150, -3), (200, -7)]         # g of sugar in a litre, percent


@figure("p3-11-carrot-crossing", size=(WIDE, 3.2), aspect="auto", kind="graph",
        alt="Change of mass in percent against moles of sugar in a litre. Five dots from plus 12 percent in water to minus 7 percent at 0.58. A curve through them crosses zero at 0.35 moles in a litre. Above zero the stick takes water in, below zero it gives water away.")
def carrot(c):
    page(c, WIDE, 3.2)
    f = graph(c, (0, 0.65), (-10, 15), (1.4, 1.25, 10.2, 7.1), [0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6], [-10, -5, 0, 5, 10, 15], "sugar in mol/L", "change of the mass in percent", left=1.0)
    rect(c, *f(0, 0), *f(0.65, 15), tint(WATER, 0.9), None)
    rect(c, *f(0, -10), *f(0.65, 0), tint(SUGAR, 0.92), None)
    c.segment(tuple(f(0, 0)), tuple(f(0.65, 0)), color="ink", width=1.0)
    pts = [(g / 342.3, d) for g, d in POINTS]
    zero = pts[2][0] + (pts[3][0] - pts[2][0]) * 2 / 5
    assert round(zero, 2) == 0.35
    c.path([tuple(f(*p)) for p in pts], color="#C2410C", width=1.8, smooth=True)
    for p in pts:
        dot(c, f(*p), "#C2410C", 0.095)
    dot(c, f(zero, 0), "ink", 0.12, True)
    c.segment(tuple(f(zero, -0.6)), tuple(f(zero, -10)), color="ink", width=0.9, dash="dashed")
    words(c, *f(zero + 0.015, -8.7), "0.35 mol/L", pos="right")
    words(c, *f(0.63, 12.8), "water goes in", WATER, pos="left")
    words(c, *f(0.02, -5.6), "water goes out", SUGAR, pos="right")
