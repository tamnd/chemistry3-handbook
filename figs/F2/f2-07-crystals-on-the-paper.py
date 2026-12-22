"""F2, Chapter 7, fig:cry-crystals-on-the-paper. The air through a cake with a crack, and through one that is pressed flat."""

from _f2_07 import PAPER, PUSH, SAND, STEEL, dots, tint

from chb.figlib import WIDE, figure


@figure("f2-07-crystals-on-the-paper", size=(WIDE, 2.2), panels=2, kind="apparatus",
        alt="Two cups of a suction funnel with a layer of crystals. Left: a wide crack goes through the layer, and three arrows of air run together into it. Right: a stopper presses the layer flat "
            "from above, and arrows of air go through it over its whole width.")
def cake(a, b):
    for c in (a, b):
        c.view(-5.2, 5.2, -2.6, 6.6)
        for s in (-1, 1):
            c.path([(s * 3.8, 6.0), (s * 3.8, -0.4), (s * 0.9, -1.6), (s * 0.8, -2.5)], color=STEEL, width=1.4)
        c.segment((-3.8, -0.05), (3.8, -0.05), color=STEEL, width=2.2, dash="dotted")
        c.segment((-3.7, 0.12), (3.7, 0.12), color=PAPER, width=1.4)
    left = [(-3.7, 0.2), (0.05, 0.2), (-0.25, 0.9), (0.05, 1.5), (-0.45, 2.4), (-3.7, 2.5)]
    right = [(3.7, 0.2), (0.65, 0.2), (0.4, 0.9), (0.75, 1.5), (0.45, 2.4), (3.7, 2.5)]
    for piece in (left, right):
        a.path(piece, closed=True, fill=tint(SAND, 0.55), color=SAND, width=0.8)
    dots(a, lambda x, y: x < -0.7 or x > 1.0, (-3.5, 3.5, 0.4, 2.3), 90, 0.09, 4)
    for x in (-2.2, 0.2, 2.5):
        a.path([(x, 5.0), (x * 0.55 + 0.1, 3.5), (0.15, 2.5)], color=PUSH, width=1.4, smooth=True)
    a.arrow((0.15, 2.5), (0.2, -0.9), color=PUSH, width=1.6)
    b.rounded_rect(-3.75, 0.2, 3.75, 1.9, 0.05, fill=tint(SAND, 0.55), color=SAND, width=0.8)
    dots(b, lambda x, y: True, (-3.5, 3.5, 0.4, 1.7), 90, 0.09, 4)
    b.path([(-2.4, 1.95), (2.4, 1.95), (2.4, 2.5), (0.5, 2.5), (0.5, 5.9), (-0.5, 5.9), (-0.5, 2.5), (-2.4, 2.5)], closed=True, fill=tint(STEEL, 0.75), color=STEEL, width=1.0)
    for x in (-3.0, -1.5, 0.0, 1.5, 3.0):
        b.arrow((x, 1.4), (x * 0.9, -0.85 if abs(x) < 2 else -0.35), color=PUSH, width=1.3)
