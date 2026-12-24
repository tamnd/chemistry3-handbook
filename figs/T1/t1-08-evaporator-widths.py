"""T1, Chapter 8, Section 6. The energy of the evaporator as bands, with widths in proportion."""

from _t1 import ENERGY, MASS, SUGAR, page, words
from _t1_08 import rect
from _t1_sankey import Bands

from chb.figlib import FULL, figure

H = 2.8
IN, WALL, TOP, SYR = 304.0, 1811.7, 2058.1, 57.6
assert abs(IN + WALL - TOP - SYR) < 0.05 and SYR / (IN + WALL) < 0.03


@figure("t1-08-evaporator-widths", size=(FULL, H), kind="drawing",
        alt="Bands whose width is the energy. Into the pan go a wide band of 1811.7 megajoules through the wall and a narrow one of 304 with the juice. Out of it go a very wide band of 2058.1 megajoules with the steam and a thin one of 57.6 with the syrup.")
def way(c):
    page(c, FULL, H)
    s = Bands(c, 520.0)
    y = 3.2
    ins = s.split(y, [IN, WALL])
    outs = s.split(y, [TOP, SYR])
    s.band((3.2, ins[0] + 0.55), (5.9, ins[0]), IN, SUGAR)
    s.band((3.2, ins[1] - 0.25), (5.9, ins[1]), WALL, ENERGY)
    s.band((7.5, outs[0]), (10.1, outs[0] + 0.35), TOP, ENERGY, 0.7)
    s.band((7.5, outs[1]), (10.1, outs[1] - 0.6), SYR, SUGAR)
    half = s.wide(IN + WALL) / 2
    rect(c, 5.9, y - half - 0.12, 7.5, y + half + 0.12, width=1.3, colour=MASS, fill="white")
    words(c, 6.7, y, "pan")
    words(c, 3.05, ins[0] + 0.55, ["with the juice", "304 MJ"], pos="left", colour=SUGAR)
    words(c, 3.05, ins[1] - 0.25, ["through the wall", "1811.7 MJ"], pos="left", colour=ENERGY)
    words(c, 10.25, outs[0] + 0.35, ["with the steam", "2058.1 MJ"], pos="right", colour=ENERGY)
    words(c, 10.25, outs[1] - 0.6, ["with the syrup", "57.6 MJ"], pos="right", colour=SUGAR)
    s.ruler(0.5, 0.35, 500, "500 MJ")
