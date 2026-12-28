"""T6, Chapter 5, fig:hys-feed-as-coolant. The outlet warms the inlet. A ring for the heat, a straight way for A."""

from _t6 import BACK, GREY, MADE, REMOVED, TANK, page, rect, says, tint, words
from _t6_05 import HOT, same, share
from _vessels import batch

from chb.figlib import FULL, figure

x = share(HOT)
warm = 300 + 0.75 * (HOT - 300)
same(warm, 389.0, 1)
same(warm + 30 * x, 418.7, 1)
same(300 + 30 * x, 329.7, 1)


@figure("t6-05-feed-as-coolant", size=(FULL, 2.9), kind="drawing",
        alt="A flow scheme. A feed of 300 kelvins goes through an exchanger and arrives at a stirred tank with 389 kelvins. The "
            "tank has 419 kelvins. Its outlet goes back through the exchanger, warms the feed with three red arrows, and leaves "
            "with 330 kelvins.")
def views(c):
    page(c, FULL, 2.9)
    rect(c, 3.1, 1.75, 6.5, 5.15, colour=GREY, width=1.4, fill=tint(GREY, 0.92), layer=BACK)
    words(c, 4.8, 6.0, "exchanger")
    def lane(pts, ink):
        c.path(pts, color=ink, width=3.0)
    lane([(0.6, 4.5), (6.5, 4.5)], REMOVED)
    c.arrow((6.5, 4.5), (8.55, 4.5), color=REMOVED, width=3.0)
    batch(c, 10.6, 1.9, w=2.8, h=2.6, left=1 - share(HOT), colour=TANK)
    c.path([(8.4, 4.5), (9.65, 4.5)], color=REMOVED, width=3.0)
    c.arrow((9.65, 4.5), (9.65, 3.95), color=REMOVED, width=3.0)
    lane([(9.2, 2.45), (6.5, 2.45)], MADE)
    c.arrow((6.5, 2.45), (0.7, 2.45), color=MADE, width=3.0)
    for u in (3.8, 4.8, 5.8):
        c.arrow((u, 2.75), (u, 4.2), color=MADE, width=1.6)
    words(c, 1.75, 4.9, "300 K", colour=REMOVED)
    words(c, 7.65, 4.9, "389 K", colour=REMOVED)
    words(c, 7.75, 2.05, "419 K", colour=MADE)
    words(c, 1.75, 2.05, "330 K", colour=MADE)
    words(c, 4.8, 1.35, "heat goes over, A does not", colour="mutedtext")
    words(c, 11.45, 1.4, ["tank: 419 K"], colour=TANK)
    says(c, 13.2, 0.35, "computed, an invented tank, not to scale")
