"""T1, Chapter 1. The ring of the mill: what the drum throws out goes back into the pan."""

from _t1 import MUD, ROUND, SUGAR, page, tint, words
from _t1_flowsheet import Sheet
from _t1_mill import MILL

from chb.figlib import FULL, MARK, figure

H = 2.6


def grains(c, x, y, stream):
    """The dirt and the sugar of a stream as grains: one for each tonne, in two rows."""
    for row, (sub, colour) in enumerate((("sugar", SUGAR), ("other", MUD))):
        n = round(MILL[stream].get(sub, 0))
        for i in range(n):
            px, py = x + 0.13 * (i - (n - 1) / 2), y - 0.17 * row
            if sub == "sugar":
                c.path([(px - 0.05, py - 0.05), (px + 0.05, py - 0.05), (px + 0.05, py + 0.05), (px - 0.05, py + 0.05)], closed=True,
                       color="ink", width=0.35, fill=tint(colour, 0.5), layer=MARK)
            else:
                c.circle((px, py), 0.055, color="ink", width=0.35, fill=tint(colour, 0.1), layer=MARK)


@figure("t1-01-round-again", size=(FULL, H), kind="drawing",
        alt="Two boxes, make crystals and spin. Syrup, stream 10, enters the first, steam leaves it, and stream 12 carries grains of sugar in syrup to the second. From spin the violet arrow 13 runs back over the top into make crystals. Wet sugar, stream 15, leaves to the right, and molasses, stream 14, leaves below. Small squares are sugar and small dots are dirt: the one dot that comes in with stream 10 leaves with stream 14, and three go round.")
def way(c):
    page(c, FULL, H)
    s = Sheet(c)
    y = 2.9
    s.unit("pan", 4.1, y, "make crystals", w=2.4)
    s.unit("spin", 9.0, y, "spin", w=1.6)
    s.go(10, (0.2, y), "pan", "syrup", at=0.55, where=(0.15, y - 0.45, "right"))
    s.go(11, "pan", (4.1, 1.1), "steam", out="bottom", kind="gone", where=(4.45, 1.25, "right"))
    s.go(12, "pan", "spin", ["grains", "in syrup"], where=(6.75, y - 0.8, "center"))
    s.go(13, "spin", "pan", out="top", into="top", via=[(9.0, 5.0), (4.1, 5.0)], kind="round", width=1.8)
    s.go(14, "spin", (9.0, 1.1), "molasses", out="bottom", kind="gone", where=(9.35, 1.25, "right"))
    s.go(15, "spin", (12.9, y), "wet sugar", where=(13.3, y - 0.6, "left"))
    words(c, 6.55, 6.05, "the syrup that goes round again", colour=ROUND)
    grains(c, 1.35, y + 0.6, 10)
    grains(c, 6.75, y + 0.6, 12)
    grains(c, 7.9, 5.45, 13)
    grains(c, 11.4, y + 0.6, 15)
    grains(c, 9.9, 0.85, 14)
    words(c, 0.35, 0.3, "Squares: sugar. Dots: dirt. One for each tonne.", pos="right", colour="mutedtext")
