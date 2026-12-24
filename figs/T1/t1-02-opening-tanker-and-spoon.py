"""T1, Chapter 2, the opening. A tanker, a spoon, a tap and a clock at one table."""

from _t1 import BACK, GREY, page, tint, words
from _t1_02 import METAL, clock, stream, tap

from chb.figlib import FULL, figure

H = 2.15
PAPER = "#C9B18A"


@figure("t1-02-opening-tanker-and-spoon", size=(FULL, H), kind="drawing",
        alt="A long table. On it stand, from left to right, a small lorry with a tank and the words 20 tonnes of milk, a teaspoon with the words 5 millilitres, a running tap over a cup, and a stopwatch.")
def way(c):
    page(c, FULL, H)
    base = 1.2
    c.path([(0.2, base), (13.2, base), (13.2, base - 0.28), (0.2, base - 0.28)], closed=True, color="#8A6D3B", fill=tint(PAPER, 0.4), layer=BACK)
    for x in (0.7, 12.5):
        c.path([(x, base - 0.28), (x + 0.25, base - 0.28), (x + 0.25, 0.2), (x, 0.2)], closed=True, color="#8A6D3B", fill=tint(PAPER, 0.4), layer=BACK)
    y = base + 0.45
    c.rounded_rect(1.75, y + 0.2, 5.9, y + 2.0, 0.75, width=1.2, fill="#F5F5F4")
    c.path([(0.55, y), (1.6, y), (1.6, y + 1.75), (1.05, y + 1.75), (0.55, y + 0.95)], closed=True, width=1.2, fill=tint("#1F6FB8", 0.55))
    c.path([(0.78, y + 0.98), (1.42, y + 0.98), (1.42, y + 1.55), (1.13, y + 1.55)], closed=True, width=0.8, fill="white")
    c.path([(0.45, y), (6.0, y), (6.0, y + 0.18), (0.45, y + 0.18)], closed=True, width=1.0, fill=tint(GREY, 0.4))
    for x in (1.1, 2.6, 4.7, 5.45):
        c.circle((x, base + 0.33), 0.32, fill=tint("#1b1b1b", 0.25), width=1.0)
        c.circle((x, base + 0.33), 0.12, fill="white", width=0.8)
    words(c, 3.85, y + 1.1, "20 tonnes of milk")
    # the spoon, leaning on nothing: it lies on the table, seen from the side
    c.path([(6.75, base + 0.14), (6.95, base + 0.02), (7.35, base + 0.02), (7.6, base + 0.16), (8.95, base + 0.3), (8.95, base + 0.4), (7.55, base + 0.27),
            (6.75, base + 0.22)], closed=True, width=0.9, fill=tint(METAL, 0.45))
    words(c, 7.8, base + 0.85, "5 mL")
    tap(c, 9.75, base + 2.35, 0.9, wall=1.15)
    stream(c, 9.75, base + 0.5, base + 2.35, 0.08)
    c.path([(9.3, base + 0.95), (9.42, base + 0.02), (10.08, base + 0.02), (10.2, base + 0.95)], width=1.1)
    c.path([(9.36, base + 0.5), (10.14, base + 0.5)], color="#1F6FB8", width=1.0)
    clock(c, 12.0, base + 0.78, 0.75, 0.2)
    words(c, 6.73, 0.55, "How much is there? And how much each hour?", colour="mutedtext")
