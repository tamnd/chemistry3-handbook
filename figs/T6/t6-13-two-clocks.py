"""T6, Chapter 13, section 1. A molecule and a catalyst have two clocks."""

import math

from _t6 import GREY, LINE, TUBE, page, says, tint, words
from _t6_13 import LIVE

from chb.figlib import FILL, FULL, MARK, figure

H = 2.35


@figure("t6-13-two-clocks", size=(FULL, H), kind="drawing",
        alt="Two clock faces. On the left one the hand goes round once in 5 seconds, the stay of a molecule. On the right one half of the way takes 100 days, in which half of the activity is lost. Between them stands a factor of 1.7 million.")
def draw(c):
    page(c, FULL, H)
    for x, col in ((2.75, TUBE), (10.7, LIVE)):
        c.circle((x, 3.65), 1.75, fill="#ffffff", color=LINE, width=1.8)
        for k in range(12):
            t = math.pi * k / 6
            c.segment((x + 1.55 * math.sin(t), 3.65 + 1.55 * math.cos(t)), (x + 1.7 * math.sin(t), 3.65 + 1.7 * math.cos(t)), color=LINE, width=1.4 if k % 3 == 0 else 0.7)
        c.circle((x, 3.65), 0.09, fill=LINE, color=LINE, width=0.5, layer=MARK)
        c.segment((x, 3.65), (x, 5.0), color=col, width=2.6)
    c.path([(2.75 + 1.05 * math.sin(t), 3.65 + 1.05 * math.cos(t)) for t in (0.25 + 5.7 * i / 60 for i in range(61))], color=TUBE, width=1.6, arrow="->")
    c.path([(10.7, 3.65)] + [(10.7 + 1.4 * math.sin(math.pi * i / 40), 3.65 + 1.4 * math.cos(math.pi * i / 40)) for i in range(41)], closed=True, color=None, width=0, fill=tint(LIVE, 0.75), layer=FILL)
    c.path([(10.7 + 1.05 * math.sin(t), 3.65 + 1.05 * math.cos(t)) for t in (0.2 + 2.75 * i / 40 for i in range(41))], color=LIVE, width=1.6, arrow="->")
    c.segment((10.7, 3.65), (10.7, 2.3), color=LIVE, width=2.0, dash="dashed")
    words(c, 2.75, 1.1, ["one stay of a molecule:", "5 s for the whole round"])
    words(c, 10.7, 1.1, ["half of the activity gone:", "100 days for half of the round"])
    c.path([(4.75, 3.65), (8.7, 3.65)], color=GREY, width=1.2, arrow="<->")
    words(c, 6.72, 4.2, "1.7 million stays")
    words(c, 6.72, 3.15, "in 100 days", colour="mutedtext")
    says(c, 13.35, 0.2, "drawn, not to scale")
