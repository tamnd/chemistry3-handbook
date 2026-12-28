"""T2, Chapter 9, fig:dst-lines-touch. The least reflux: the two lines meet on the curve, and the steps crowd into the corner."""

from _t2_09 import FULL, GREY, LOWER, MOLECULES, UPPER, X_B, X_F, Column, dot, frame, graph, least, page, rect, square, vapour, words

from chb.figlib import figure

R, XP, YP = least()
assert round(R, 2) == 1.10 and round(YP, 3) == 0.714
EDGE = Column(R, most=60)
assert min(x for x, _ in EDGE.floors) > X_F - 1e-9


@figure("t2-09-lines-touch", size=(FULL, 3.45), kind="graph",
        alt="The square with the curve. The upper and the lower line meet on the curve over 0.50. Steps from the top get smaller and smaller "
            "and pile up in this corner. A second picture shows the corner enlarged, where many small steps crowd together.")
def views(c):
    page(c, FULL, 3.45)
    g = square(c, 1.4, 1.4, 6.4)
    frame(c, g, EDGE)
    c.path([g(*p) for p in EDGE.path(40)], color="ink", width=1.1)
    y, up = X_B, [(X_B, X_B)]                                      # the same from below: up to the curve, then across to the lower line
    while len(up) < 90:
        top = vapour(y)
        x = X_B + (top - X_B) / EDGE.slope
        up += [(y, top), (x, top)]
        y = x
    c.path([g(*p) for p in up], color="ink", width=1.1)
    a, b, lo, hi = 0.47, 0.58, 0.68, 0.79
    c.polygon([g(a, lo), g(b, lo), g(b, hi), g(a, hi)], fill=None, color=GREY, width=1.0)
    h = graph(c, (8.9, 2.5, 13.0, 6.6), (a, b), (lo, hi), [0.5, 0.55], [0.7, 0.75], "$x$", over=0)
    rect(c, 8.9, 2.5, 13.0, 6.6, colour=GREY, width=1.0)
    inside = lambda pts: [h(*p) for p in pts if a - 1e-9 <= p[0] <= b + 1e-9 and lo - 1e-9 <= p[1] <= hi + 1e-9]  # noqa: E731
    c.path(inside([(a + (b - a) * i / 60, vapour(a + (b - a) * i / 60)) for i in range(61)]), color=MOLECULES, width=1.8)
    c.path(inside([(XP + (b - XP) * i / 60, EDGE.top(XP + (b - XP) * i / 60)) for i in range(61)]), color=UPPER, width=1.6)
    c.path(inside([(XP - 0.0299 * i / 60, EDGE.low(XP - 0.0299 * i / 60)) for i in range(61)]), color=LOWER, width=1.6)
    c.path(inside([p for p in EDGE.path(40) if p[0] < b]), color="ink", width=1.0)
    dot(c, h(XP, YP), r=0.08)
    words(c, 8.55, 7.45, f"$R = {R:.2f}$", pos="right")
    words(c, 10.9, 6.95, "the corner, enlarged", colour="mutedtext")
    words(c, 8.55, 0.95, "The steps never pass this point.", pos="right")
