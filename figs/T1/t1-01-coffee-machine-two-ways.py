"""T1, Chapter 1. A coffee machine cut open, and the same machine as a box with arrows."""

from _t1 import ENERGY, GREY, MUD, WATER, page, tint, words
from _t1_flowsheet import Sheet

from chb.figlib import BACK, FILL, FULL, MARK, figure

H = 2.9
COFFEE, GROUNDS = "#8A4B14", "#3F2A1A"


def poly(c, pts, colour, k, layer=FILL):
    c.path(pts, closed=True, color=None, fill=tint(colour, k), layer=layer)


@figure("t1-01-coffee-machine-two-ways", size=(FULL, H), kind="drawing",
        alt="Left: a coffee machine cut open, with a tank of water, a heated pipe that goes up, a funnel with a paper filter and wet powder, a jug with coffee and a little steam. Right: a box with the word brew. Water and powder go in; coffee, wet grounds and steam come out, in the same colours.")
def way(c):
    page(c, FULL, H)
    # the tank and the pipe
    poly(c, [(0.4, 1.7), (1.7, 1.7), (1.7, 4.6), (0.4, 4.6)], WATER, 0.55)
    c.path([(0.4, 5.5), (0.4, 1.7), (1.7, 1.7), (1.7, 5.5)], width=1.1)
    c.path([(1.05, 1.7), (1.05, 0.75), (2.15, 0.75), (2.15, 6.2), (3.55, 6.2), (3.55, 5.75)], color=WATER, width=3.2)
    c.path([(1.25, 0.45), (2.35, 0.45)], color=ENERGY, width=2.4)
    words(c, 2.5, 0.42, "heater", pos="right", colour=ENERGY)
    words(c, 1.05, 3.2, "water")
    # the funnel with the powder
    poly(c, [(2.75, 5.1), (4.35, 5.1), (3.8, 3.85), (3.3, 3.85)], GROUNDS, 0.35)
    c.path([(2.55, 5.55), (3.3, 3.8), (3.8, 3.8), (4.55, 5.55)], width=1.1)
    for k in range(3):
        c.segment((3.55, 3.7 - 0.28 * k), (3.55, 3.55 - 0.28 * k), color=COFFEE, width=1.8)
    # the jug
    poly(c, [(2.75, 1.05), (4.35, 1.05), (4.35, 2.15), (2.75, 2.15)], COFFEE, 0.3)
    c.path([(2.75, 2.85), (2.75, 1.05), (4.35, 1.05), (4.35, 2.85)], width=1.1)
    c.path([(4.35, 2.5), (4.8, 2.5), (4.8, 1.5), (4.35, 1.5)], width=1.1)
    for x in (2.75, 3.15, 3.95, 4.35):
        c.path([(x, 5.75), (x + 0.1, 6.0), (x - 0.1, 6.3), (x, 6.6)], color=GREY, width=0.8, smooth=True, layer=MARK)
    words(c, 4.75, 4.6, ["wet", "grounds"], pos="right")
    words(c, 4.95, 2.0, "coffee", pos="right")
    words(c, 4.6, 6.4, "steam", pos="right")
    # the line between the two, and the box
    c.segment((6.45, 0.4), (6.45, 6.9), color="muted", width=0.5, dash="dashed", layer=BACK)
    s = Sheet(c)
    s.unit("brew", 9.9, 3.6, "brew", w=1.8, h=2.2, colour=GREY)
    s.go(None, (7.8, 4.2), "brew", enter=0.6, colour=WATER, width=1.8)
    s.go(None, (7.8, 3.0), "brew", enter=-0.6, colour=GROUNDS, width=1.8)
    s.go(None, "brew", (12.0, 3.6), colour=COFFEE, width=1.8)
    s.go(None, "brew", (9.9, 1.4), out="bottom", colour=GROUNDS, width=1.8)
    s.go(None, "brew", (9.9, 5.8), out="top", colour=GREY, width=1.2)
    words(c, 7.7, 4.2, "water", pos="left")
    words(c, 7.7, 3.0, "powder", pos="left")
    words(c, 12.05, 3.6, "coffee", pos="right")
    words(c, 9.9, 1.1, "wet grounds")
    words(c, 9.9, 6.1, "steam")
    assert MUD
