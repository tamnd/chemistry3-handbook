"""T2, Chapter 10, fig:abx-history-coal-gas. A gas works of the 1800s."""

from _t2 import FILL, MAIN, WATER, page, tint, words
from _t2_10 import math, random, rect, shower

from chb.figlib import FULL, figure

BRICK, IRON = "#A65A3A", "#4B5563"


@figure("t2-10-history-coal-gas", size=(FULL, 3.0), kind="story",
        alt="A row of drawings on one ground line. A brick house with ovens and a chimney, a cooler, two tall washing towers with "
            "water running down, a round gas holder, and a street lamp that burns.")
def views(c):
    page(c, FULL, 3.0)
    rng = random.Random(2)
    c.segment((0.3, 1.5), (13.2, 1.5), color="ink", width=1.4)
    rect(c, 0.5, 1.5, 2.9, 3.6, colour=BRICK, fill=BRICK, k=0.7)
    c.polygon([(0.35, 3.6), (3.05, 3.6), (1.7, 4.6)], fill=tint(BRICK, 0.5), color=BRICK, width=1.0, layer=FILL)
    rect(c, 2.2, 3.9, 2.6, 6.6, colour=BRICK, fill=BRICK, k=0.6)
    for k in range(5):
        c.circle((2.5 + 0.28 * k, 6.85 + 0.12 * k), 0.13 + 0.035 * k, color=tint(IRON, 0.5), width=0.6, fill=tint(IRON, 0.75), layer=MAIN)
    for x in (0.95, 1.7, 2.45):
        c.circle((x, 2.3), 0.24, color=IRON, width=1.0, fill=tint("#D9480F", 0.35), layer=MAIN)
    c.path([(3.0, 3.0), (3.6, 3.0), (3.6, 4.6)], color=IRON, width=3.0)
    for k in range(4):
        c.path([(3.6 + 0.3 * k, 1.9 if k % 2 else 4.6), (3.9 + 0.3 * k, 1.9 if k % 2 else 4.6)], color=IRON, width=2.4)
        c.segment((3.9 + 0.3 * k, 1.9), (3.9 + 0.3 * k, 4.6), color=IRON, width=2.4)
    c.segment((3.6, 1.9), (3.6, 4.6), color=IRON, width=2.4)
    c.path([(4.8, 1.9), (5.3, 1.9)], color=IRON, width=3.0)
    for i, x in enumerate((5.3, 7.0)):
        rect(c, x, 1.5, x + 1.2, 6.4, colour=IRON, fill=IRON, k=0.86, width=1.5)
        for y in (2.4, 3.1, 3.8, 4.5, 5.2):
            for k in range(4):
                rect(c, x + 0.1 + 0.26 * k, y, x + 0.3 + 0.26 * k, y + 0.28, colour=BRICK, fill=BRICK, k=0.55, width=0.5, layer=MAIN)
        shower(c, x + 0.1, x + 1.1, 6.1, n=6, deep=0.4)
        for k in range(4):
            c.segment((x + 0.23 + 0.26 * k, 2.3), (x + 0.23 + 0.26 * k, 1.75), color=WATER, width=0.9, dash="dashed")
    c.path([(5.9, 6.4), (5.9, 6.9), (6.75, 6.9), (6.75, 1.9), (7.0, 1.9)], color=IRON, width=2.6)
    c.path([(7.6, 6.4), (7.6, 6.9), (8.6, 6.9), (8.6, 1.9), (9.1, 1.9)], color=IRON, width=2.6)
    rect(c, 9.1, 1.5, 11.3, 4.4, colour=IRON, fill=IRON, k=0.78, width=1.5)
    c.path([(9.1 + 2.2 * k / 20, 4.4 + 0.45 * math.sin(math.pi * k / 20)) for k in range(21)], closed=True, color=IRON, width=1.4, fill=tint(IRON, 0.65), layer=FILL)
    c.segment((9.1, 3.0), (11.3, 3.0), color=IRON, width=0.8)
    c.path([(11.3, 1.8), (12.4, 1.8), (12.4, 4.3)], color=IRON, width=2.0)
    c.polygon([(12.15, 4.3), (12.65, 4.3), (12.8, 5.0), (12.0, 5.0)], fill="#FCD34D", color=IRON, width=1.2, layer=MAIN)
    c.polygon([(11.95, 5.0), (12.85, 5.0), (12.4, 5.4)], fill=IRON, color=IRON, width=1.0, layer=MAIN)
    for x, t in ((1.7, ["coal in", "hot ovens"]), (4.3, ["cooler"]), (6.8, ["washing", "towers"]), (10.2, ["gas holder"]), (12.4, ["lamp"])):
        words(c, x, 0.8, t)
