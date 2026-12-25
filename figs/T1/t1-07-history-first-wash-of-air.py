"""T1, Chapter 7, history. Vapour that climbs against liquid that runs down: the idea of 1902 as a scheme."""

from _t1 import arrow, page, words
from _t1_07 import GREY, VAP, WATER, rect, tint

from chb.figlib import FULL, figure

H = 3.2
OXY, NIT = "#C81E3A", "#2F5BB7"


@figure("t1-07-history-first-wash-of-air", size=(FULL, H), kind="drawing",
        alt="A tall column with five shelves. Liquid air enters at the top and runs down from shelf to shelf. At the bottom stands a pool that boils, and vapour climbs through the shelves. Beside the column a wedge shows the share of oxygen, which grows from top to bottom. At the top nitrogen leaves with some oxygen in it, at the bottom oxygen.")
def way(c):
    page(c, FULL, H)
    x0, x1 = 5.0, 7.8
    c.rounded_rect(x0, 0.6, x1, 7.2, 0.4, color="ink", width=1.4, fill="white")
    rect(c, x0 + 0.04, 1.0, x1 - 0.04, 1.75, colour=None, fill=tint(WATER, 0.6))
    c.segment((x0, 1.75), (x1, 1.75), color=WATER, width=1.0)
    for r, u, v in ((0.07, 5.5, 1.3), (0.09, 6.2, 1.5), (0.06, 6.9, 1.25), (0.08, 7.3, 1.55)):
        c.circle((u, v), r, color=WATER, width=0.8, fill="white")
    for k in range(5):
        y = 2.7 + 0.8 * k
        a, b = (x0, x1 - 0.7) if k % 2 else (x0 + 0.7, x1)
        rect(c, a, y, b, y + 0.13, colour=None, fill=tint(WATER, 0.5))
        c.segment((a, y), (b, y), width=1.2)
        fall = b + 0.18 if k % 2 else a - 0.18
        arrow(c, [(fall, y + 0.1), (fall, y - 0.5)], colour=WATER, width=1.2)
    for y in (2.05, 2.85, 3.65, 4.45, 5.25):
        arrow(c, [(6.4, y), (6.4, y + 0.5)], colour=VAP, width=1.2)
    arrow(c, [(2.6, 6.4), (5.0, 6.4), (5.35, 6.4)], colour=WATER, width=1.5)
    words(c, 2.4, 6.4, "liquid air", pos="left", colour=WATER)
    arrow(c, [(6.4, 7.2), (6.4, 7.75), (8.6, 7.75)], colour=VAP, width=1.5)
    words(c, 8.75, 7.75, "nitrogen, with some oxygen", pos="right", colour=NIT)
    arrow(c, [(7.8, 1.3), (8.6, 1.3)], colour=OXY, width=1.5)
    words(c, 8.75, 1.3, "oxygen", pos="right", colour=OXY)
    c.path([(9.6, 2.4), (11.0, 2.4), (9.6, 6.6)], closed=True, color=OXY, width=1.0, fill=tint(OXY, 0.6))
    words(c, 11.2, 3.0, ["share of", "oxygen"], pos="right", colour=OXY)
    words(c, 4.7, 4.3, ["liquid", "runs down"], pos="left", colour=WATER)
    words(c, 4.7, 2.6, ["vapour", "climbs"], pos="left", colour=VAP)
    words(c, 4.7, 1.3, "it boils here", pos="left", colour=GREY)
