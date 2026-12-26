"""T2, Chapter 1, fig:stw-cage-that-opens. One molecule in its cage, a gap that opens, and the molecule in the next cage."""

from _t2 import GREY, MOLECULES, WATER, tint, words
from _t2_01 import FILL, MARK, math, page

from chb.figlib import FULL, figure


@figure("t2-01-cage-that-opens", size=(FULL, 2.4), kind="particles",
        alt="Three panels. In the first a green molecule is shut in by six neighbours. In the second two neighbours have moved apart "
            "and there is a gap. In the third the green molecule has gone through the gap, and the old place is taken.")
def views(c):
    page(c, FULL, 2.4)
    r = 0.42
    ring = [(0.95 * math.cos(math.radians(60 * k + 30)), 0.95 * math.sin(math.radians(60 * k + 30))) for k in range(6)]
    far = [(1.78, 0.98), (1.78, -0.98)]


    def ball(x, y, ink, k):
        c.circle((x, y), r, fill=tint(ink, k), color=ink, width=0.9, layer=FILL)


    for i, name in enumerate(("it rattles in its cage", "a gap opens", "it sits in the next cage")):
        x, y = 1.75 + 4.45 * i, 3.45
        words(c, x + 0.45, 1.25, name)
        for k, (a, b) in enumerate(ring):
            push = 0.0
            if i == 1 and k in (0, 5):
                push = 0.3 if k == 0 else -0.3
            ball(x + a, y + b + push, WATER, 0.62)
        for a, b in far:
            ball(x + a + 0.1, y + b * (1.25 if i == 1 else 1.0), WATER, 0.62)
        if i == 0:
            ball(x, y, MOLECULES, 0.1)
            c.path([(x + a, y + b) for a, b in [(0, 0), (0.17, 0.1), (-0.12, 0.16), (0.06, -0.17), (0.2, -0.05), (-0.18, -0.08)]],
                    color="#FFFFFF", width=1.1, layer=MARK)
        elif i == 1:
            ball(x + 0.1, y, MOLECULES, 0.1)
            c.arrow((x + 0.6, y), (x + 1.75, y), color=MOLECULES, width=1.9)
        else:
            ball(x + 1.78, y, MOLECULES, 0.1)
            c.circle((x, y), r, color=GREY, width=0.9, dash="dashed")
            words(c, x, y, "gap", colour="mutedtext")
    words(c, 6.73, 0.45, "most moves lead back to the old place", colour="mutedtext")
