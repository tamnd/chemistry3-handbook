"""T6, Chapter 12, Problems. The same air in a shallow and in a deep tank."""

import math

from _t6 import GREY, LINE, TANK, page, rect, says, words
from _t6_12 import bubble, liquid

from chb.figlib import FULL, figure

H = 2.9


@figure("t6-12-problem-deep-tank", size=(FULL, H), kind="drawing",
        alt="Two tanks of equal width with the same pump. The left one is 0.4 metres deep, the right one 1.6 metres. The same stream of bubbles rises in both, and the deep one has four times as many bubbles in the water.")
def way(c):
    page(c, FULL, H)
    for x0, deep, n in ((2.2, 0.4, 9), (8.0, 1.6, 36)):
        h = 3.6 * deep
        liquid(c, x0, 0.9, x0 + 2.2, 0.9 + h)
        c.path([(x0, 0.9 + h + 0.3), (x0, 0.9), (x0 + 2.2, 0.9), (x0 + 2.2, 0.9 + h + 0.3)], color=LINE, width=1.8)
        c.segment((x0, 0.9 + h), (x0 + 2.2, 0.9 + h), color=TANK, width=0.9)
        for k in range(n):
            y = 1.1 + (h - 0.3) * (k + 0.5) / n
            bubble(c, x0 + 1.1 + 0.28 * math.sin(2.4 * k), y, 0.065, width=0.8, shine=False)
        rect(c, x0 + 0.75, 0.93, x0 + 1.45, 1.07, colour=LINE, width=0.8, fill=GREY)
        c.path([(x0 + 2.75, 0.9), (x0 + 2.75, 0.9 + h)], color=LINE, width=1.0, arrow="<->")
        words(c, x0 + 2.95, 0.9 + h / 2, f"{deep} m", pos="right")
    words(c, 3.3, 4.6, ["In both: 1.0 L of air", "in each minute,", "in bubbles of 2.0 mm"])
    says(c, 13.35, 0.3, "drawn, the depths to scale, the bubbles not")
