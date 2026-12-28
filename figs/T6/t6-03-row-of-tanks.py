"""T6, Chapter 3, fig:sel-row-of-tanks. Three equal tanks in a row with two chances in all, and the level of A in each of them."""

from _t6 import A, FILL, TANK, page, rect, says, tint, words
from _t6_03 import rowleft, same
from _vessels import tank

from chb.figlib import FULL, figure


@figure("t6-03-row-of-tanks", size=(FULL, 3.0), kind="apparatus",
        alt="Three stirred tanks from left to right, each a step lower than the one before, with pipes between them. The liquid "
            "gets paler from tank to tank. Under each tank a column shows the share of A: 0.60, 0.36 and 0.22. A dashed line at "
            "0.33 is the level in one large tank.")
def views(c):
    page(c, FULL, 3.0)
    s = [rowleft(3, 2) ** (k / 3) for k in (1, 2, 3)]
    for v, w_ in zip(s, (0.60, 0.36, 0.216)):
        same(v, w_, 3)
    xs = (3.0, 7.0, 11.0)
    ys = (5.0, 4.6, 4.2)
    prev = None
    for x, y, v, f in zip(xs, ys, s, [1, *s]):
        t = tank(c, x, y, w=1.9, h=1.55, left=v, feed=f, reach=0.55, arrows=False)
        if prev:
            c.path([(prev[0] - 0.35, prev[1]), (t["in"][0], prev[1]), (t["in"][0], t["in"][1])], color="ink", width=1.2, arrow="->") if abs(prev[1] - t["in"][1]) > 0.2 else c.arrow(prev, t["in"], width=1.2)
        else:
            c.arrow((t["in"][0] - 0.8, t["in"][1]), (t["in"][0] - 0.05, t["in"][1]), width=1.3)
        prev = t["out"]
    c.arrow((prev[0] - 0.3, prev[1]), (prev[0] + 0.35, prev[1]), width=1.3)
    y0, hh = 1.0, 2.6
    for x, v in zip(xs, s):
        rect(c, x - 0.55, y0, x + 0.55, y0 + hh * v, colour=A, width=1.2, fill=tint(A, 0.65), layer=FILL)
        words(c, x, y0 + 0.27, f"{v:.2f}", colour=A)
    c.segment((1.2, y0), (12.8, y0), width=1.0)
    c.segment((1.2, y0 + hh / 3), (12.4, y0 + hh / 3), color=TANK, width=1.4, dash="dashed")
    words(c, 12.5, y0 + hh / 3 + 0.62, ["one large", "tank: 0.33"], colour=TANK)
    words(c, 0.15, y0 + 1.5, ["share", "of A"], pos="right", gap=0, colour="mutedtext")
    says(c, 13.2, 0.4, "computed, first order, two chances in all")
