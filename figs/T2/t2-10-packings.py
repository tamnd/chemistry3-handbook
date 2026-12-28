"""T2, Chapter 10, fig:abx-packings. Four things to fill a tower with."""

from _t2 import BACK, FILL, page, tint, words
from _t2_10 import CLAY, math, ring, wet

from chb.figlib import FULL, figure


@figure("t2-10-packings", size=(FULL, 2.4), kind="drawing",
        alt="Four drawings in a row. A plain ring, a ring with windows in its wall, a saddle, and a pile of folded sheets.")
def views(c):
    page(c, FULL, 2.4)
    ring(c, 1.9, 3.5, 1.25, -0.25, wet=False)
    ring(c, 5.1, 3.5, 1.25, 0.2, wet=False, window=True)
    turn = lambda r, a: (8.0 + r * math.cos(a), 4.55 + 0.9 * r * math.sin(a))     # noqa: E731
    arc_ = [math.pi * (1 + i / 30) for i in range(31)]
    c.path([*[turn(1.4, a) for a in arc_], *[(x + 0.35, y + 0.42) for x, y in reversed([turn(1.4, a) for a in arc_])]], closed=True, color=CLAY, width=0.9, fill=tint(CLAY, 0.45), layer=BACK)
    c.path([*[turn(1.4, a) for a in arc_], *[turn(1.0, a) for a in reversed(arc_)]], closed=True, color=CLAY, width=0.9, fill=tint(CLAY, 0.7), layer=FILL)
    for k in range(5):
        x = 10.45 + 0.5 * k
        zig = [(x + (0.15 if j % 2 else -0.15), 2.2 + 0.3 * j) for j in range(9)]
        c.path([*zig, *[(px + 0.36, py + 0.14) for px, py in reversed(zig)]], closed=True, color=CLAY, width=0.9, fill=tint(CLAY, 0.72 if k % 2 else 0.5), layer=FILL)
    for x, t in ((1.9, "plain ring"), (5.1, "ring with windows"), (8.15, "saddle"), (11.75, "folded sheets")):
        words(c, x, 1.2, t)
