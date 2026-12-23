"""E1, Chapter 2, fig:hai-three-bonds. Two chains of keratin and the three ways in which they hold on to each other."""

from _e1 import MINUS, PLUS, WATER, page, sign
from _e1_02 import INSIDE, STRUT, bridge

from chb.figlib import FULL, figure

CHAIN = "#92602F"


@figure("e1-02-three-bonds-of-a-curl", size=(FULL, 2.05), kind="drawing",
        alt="Two long bands side by side, the chains of keratin. Between them are three kinds of links: two dotted bars, the hydrogen bonds, opened by water; a plus "
            "beside a minus, opened by acids and bases; and a bridge of two sulfur atoms, opened by a perm.")
def three_bonds(c):
    page(c, FULL, 2.05)
    up, low = 4.2, 1.9
    for y in (up, low):
        c.path([(0.3, y), (13.1, y)], color=CHAIN, width=13)
        c.path([(0.3, y), (13.1, y)], color=INSIDE, width=10.5)
    for x in (1.3, 2.3, 3.3):
        c.segment((x, low + 0.25), (x, low + 0.75), color="ink", width=1.0)
        c.segment((x, up - 0.25), (x, up - 0.75), color="ink", width=1.0)
        c.text((x, low + 0.92), "H", pos="center")
        c.text((x, up - 0.92), "O", pos="center", color="#B91C1C")
        c.path([(x, low + 1.12), (x, up - 1.1)], color=WATER, width=2.2, dash="dotted")
    for x in (6.0, 7.4):
        c.segment((x, low + 0.25), (x, low + 0.8), color="ink", width=1.0)
        c.segment((x, up - 0.25), (x, up - 0.8), color="ink", width=1.0)
        for y, s, k in ((low + 0.95, -1, MINUS), (up - 0.95, 1, PLUS)):
            c.circle((x, y), 0.19, color="white", width=0.6, fill=k)
            sign(c, (x, y), 0.1, s)
    for x in (10.6, 11.9):
        bridge(c, (x, low + 0.25), (x, up - 0.25), r=0.17, width=3.0)
        for y in (low + 0.25 + 0.36 * 1.8, low + 0.25 + 0.64 * 1.8):
            c.text((x + 0.27, y), "S", pos="right", gap=0)
    for x, a, b in ((2.3, "hydrogen bonds", "water opens them"), (6.7, "plus beside minus", "acids and bases loosen it"), (11.25, "sulfur bridges", "a perm opens them")):
        c.text((x, 1.12), STRUT + a)
        c.text((x, 0.6), STRUT + b, color="mutedtext")
    c.text((0.3, 4.85), STRUT + "two chains of keratin", pos="right", gap=0, color="mutedtext")
