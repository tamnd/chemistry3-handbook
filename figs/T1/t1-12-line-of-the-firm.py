"""T1, Chapter 12, Section 5. The line of the firm and a larger line round the same plant."""

import math

from _t1 import GONE, arrow, dotted_box, page
from _t1_12 import GREY, WATER, coin, ears, house, tint, truck, wave, words, works

from chb.figlib import FULL, figure

H = 3.6


@figure("t1-12-line-of-the-firm", size=(FULL, H), kind="drawing",
        alt="A plant in the middle with a dotted line round it, the line of the firm. Gas and current come in from the left and ammonia leaves to the right, each with a coin on its arrow. Four other arrows have no coin: carbon dioxide goes up into the air, warm water goes down into the river, trucks drive to a village, and nitrate goes from the fields into a lake. A second, larger dotted line has the air, the river, the village, the fields and the lake inside.")
def way(c):
    page(c, FULL, H)
    dotted_box(c, 1.75, 0.15, 13.3, 8.45)
    dotted_box(c, 4.5, 3.3, 8.3, 6.15)
    works(c, 4.95, 3.65, 0.95)
    words(c, 4.5, 6.45, "line of the firm", pos="right", colour="mutedtext", gap=0)
    words(c, 1.75, 8.78, "a larger line", pos="right", colour="mutedtext", gap=0)
    for y, name in ((5.2, "gas"), (4.1, "current")):
        arrow(c, [(0.3, y), (4.75, y)], "mass")
        words(c, 3.0, y + 0.32, name)
        coin(c, 4.05, y, 0.17)
    arrow(c, [(8.0, 4.7), (10.2, 4.7)], "mass")
    words(c, 9.35, 5.05, "ammonia")
    coin(c, 8.75, 4.7, 0.17)
    # what leaves without a bill
    arrow(c, [(6.72, 5.7), (6.72, 7.5)], "gone", colour=GONE)
    words(c, 6.95, 6.95, r"$\text{CO}_2$", pos="right")
    words(c, 9.6, 7.75, "the air", colour="mutedtext")
    c.path(wave(2.0, 7.6, 1.25), color=WATER, width=3.0)
    words(c, 3.0, 0.75, "the river", colour="mutedtext")
    arrow(c, [(5.4, 3.55), (5.4, 1.55)], "gone", colour=GONE)
    words(c, 5.2, 2.45, "warm water", pos="left", gap=1)
    arrow(c, [(7.6, 3.55), (8.75, 2.2)], "gone", colour=GONE)
    truck(c, 6.65, 2.1, 0.45)
    words(c, 7.1, 1.75, "trucks", gap=1)
    for k in range(3):
        house(c, 9.05 + 0.75 * k, 1.3, 0.55)
    words(c, 9.8, 0.75, "the village", colour="mutedtext")
    ears(c, 10.55, 4.35, 8, 0.31, 0.6)
    c.segment((10.4, 4.35), (13.0, 4.35), color=GREY, width=1.0)
    words(c, 11.7, 5.4, "the fields", colour="mutedtext")
    arrow(c, [(12.1, 4.2), (12.1, 2.1)], "gone", colour=GONE)
    words(c, 11.95, 3.2, "nitrate", pos="left", gap=1)
    c.path([(12.2 + 0.85 * math.cos(k * math.pi / 30), 1.45 + 0.42 * math.sin(k * math.pi / 30)) for k in range(60)], closed=True, color=WATER, width=1.2, fill=tint(WATER, 0.7))
    words(c, 12.2, 0.75, "a lake", colour="mutedtext")
