"""T1, Chapter 1. One box in three plants."""

from _t1 import MUD, WATER, page, words
from _t1_flowsheet import Sheet

from chb.figlib import FULL, figure

H = 2.35
PLANTS = (("a dairy", "milk", "cream", "thin milk"), ("a sugar mill", ["cloudy", "juice"], ["clear", "juice{}"], "mud"),
          ("a waterworks", ["cloudy{}", "water{}"], ["settled", "water"], "mud"))


@figure("t1-01-same-box-other-name", size=(FULL, H), kind="drawing",
        alt="Three times the same box with the word part. In a dairy milk goes in, cream comes out at the top and thin milk at the bottom. In a sugar mill cloudy juice goes in, clear juice comes out at the top and mud at the bottom. In a waterworks cloudy water goes in, settled water comes out at the top and mud at the bottom.")
def way(c):
    page(c, FULL, H)
    for k, (plant, a, up, down) in enumerate(PLANTS):
        x = 2.75 + 4.45 * k
        s = Sheet(c)
        words(c, x - 0.2, 5.6, plant, colour="mutedtext")
        s.unit("p", x, 2.85, "part", w=1.2, h=1.5)
        s.go(None, (x - 1.35, 2.85), "p")
        words(c, x - 1.4, 2.85, a, pos="left")
        s.go(None, "p", (x, 4.55), out="top", colour=WATER)
        s.go(None, "p", (x, 1.15), out="bottom", colour=MUD)
        words(c, x + 0.2, 4.35, up, pos="right")
        words(c, x + 0.2, 1.3, down, pos="right")
    words(c, 6.73, 0.35, "The light things go up, the heavy things go down.", colour="mutedtext")
