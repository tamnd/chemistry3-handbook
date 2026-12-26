"""T1, Chapter 6, the lab of the dew point. The places of the things on the table."""

from _t1 import page
from _t1_06 import METAL, PALE, WATER, rect, tint, words

from chb.figlib import FULL, figure

H = 2.6


@figure("t1-06-lab-cold-glass", size=(FULL, H), kind="apparatus",
        alt="A table with a folded cloth. On the cloth stands a smooth metal cup with water. Left of it is a bowl with small pieces of ice and a spoon. Right of it lies a thermometer beside a sheet of paper. An arrow points to the wall of the cup at the height of the water.")
def way(c):
    page(c, FULL, H)
    rect(c, 0.4, 0.95, 13.05, 1.3, width=1.0, fill=tint("#8A6D3B", 0.6))
    c.rounded_rect(4.7, 1.3, 9.0, 1.55, 0.1, color="#4D7C0F", width=1.0, fill=tint("#4D7C0F", 0.6))
    x, y, w, h = 5.75, 1.58, 2.2, 3.2
    c.path([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], closed=True, width=1.6, color=METAL, fill=tint(METAL, 0.55))
    c.segment((x - 0.05, y + h), (x + w + 0.05, y + h), width=2.4, color=METAL)
    c.segment((x, y + 2.1), (x + w, y + 2.1), color=WATER, width=1.0, dash="dashed")
    words(c, x + w / 2, y + 2.45, "water", colour=WATER)
    for k in range(3):
        c.segment((x + 0.3 + 0.12 * k, y + 0.3), (x + 0.3 + 0.12 * k, y + 1.7), color="white", width=1.4)
    c.path([(1.0, 2.75), (1.35, 1.6), (1.75, 1.32), (3.1, 1.32), (3.5, 1.6), (3.85, 2.75)], closed=True, width=1.3, fill=tint("#8A6D3B", 0.8))
    for u, v in ((1.35, 2.85), (1.85, 3.05), (2.4, 2.9), (2.95, 3.05), (2.1, 3.4), (2.65, 3.45)):
        rect(c, u - 0.2, v - 0.18, u + 0.2, v + 0.18, colour=WATER, width=0.9, fill=PALE)
    c.path([(3.2, 3.0), (4.35, 4.6)], color=METAL, width=3.4)
    c.circle((3.12, 2.9), 0.2, color=METAL, width=1.2, fill=tint(METAL, 0.3))
    rect(c, 10.0, 1.32, 12.6, 1.42, width=0.8, fill="white")
    c.path([(10.3, 1.55), (12.3, 1.55), (12.3, 1.69), (10.3, 1.69)], closed=True, width=0.9, fill="white")
    c.circle((10.2, 1.62), 0.13, width=0.9, fill="#B91C1C")
    c.segment((10.2, 1.62), (11.2, 1.62), color="#B91C1C", width=2.0)
    c.path([(9.5, 4.3), (8.1, 3.6)], width=1.2, arrow="->")
    words(c, 9.6, 4.5, ["look here,", "at the outside"], pos="right", gap=0)
    words(c, 2.4, 4.3, "ice and a spoon")
    words(c, 11.3, 2.2, "thermometer, paper")
    words(c, 6.85, 5.5, "a smooth cup of metal")
    words(c, 6.85, 0.5, "a cloth under the cup", colour="mutedtext")
