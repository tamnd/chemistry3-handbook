"""T6, Chapter 3, fig:sel-lab-two-tanks-on-paper. Stairs between a rate curve and lines of one slope: the first two tanks of the lab."""

from _t6 import A, BACK, REAL, TANK, curve, mark, mol, page, plot, root, says, words
from _t6_03 import same

from chb.figlib import FULL, figure


@figure("t6-03-lab-two-tanks-on-paper", size=(FULL, 3.3), kind="drawing",
        alt="A rate curve that rises steeply at first and then flattens, on squared paper. From 1.0 on the bottom axis a line "
            "climbs to the left and meets the curve at 0.60. A dotted line goes down from there to the axis. From 0.60 a second "
            "line with the same slope climbs to the left and meets the curve at 0.28.")
def views(c):
    page(c, FULL, 3.3)
    at = plot(c, (1.4, 1.35, 9.4, 7.3), (0, 1), (0, 1), (0, 0.2, 0.4, 0.6, 0.8, 1), (0, 0.2, 0.4, 0.6, 0.8, 1), "level of A, mol/L", "rate, mol/(L min)")
    for i in range(1, 11):
        c.segment(at(i / 10, 0), at(i / 10, 1), color="light", width=0.5, layer=BACK)
        c.segment(at(0, i / 10), at(1, i / 10), color="light", width=0.5, layer=BACK)
    rate = lambda s: 1.2 * s / (0.2 + s)
    curve(c, at, rate, 0, 1, colour=REAL, width=2.4)
    feed = 1.0
    for k, v in enumerate((0.60, 0.28)):
        s = root(lambda u: rate(u) - (feed - u) / 0.45, 0, feed)
        same(s, v, 2)
        c.segment(at(feed, 0), at(s, rate(s)), color=TANK, width=2.0)
        c.segment(at(s, rate(s)), at(s, 0), color=TANK, width=1.2, dash="dotted")
        mark(c, *at(s, rate(s)), TANK, r=0.1)
        x, y = at((feed + s) / 2, rate(s) / 2)
        words(c, x + 0.1, y - 1.0, f"tank {k + 1}", pos="left", colour=TANK)
        feed = s
    words(c, 9.8, at(0, 0.98)[1], "the curve", pos="right", colour=REAL)
    words(c, 9.8, 4.3, ["Each line starts", "at the feed of its", "tank. All lines have", "the same slope."], pos="right", colour=TANK)
    words(c, 9.8, 2.1, ["Go on from 0.28."], pos="right")
    says(c, 13.2, 0.3, "computed, an invented rate")
