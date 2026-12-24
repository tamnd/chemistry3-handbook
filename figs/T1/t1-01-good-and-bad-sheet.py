"""T1, Chapter 1. One waterworks, drawn badly and drawn well."""

from _t1 import page, words
from _t1_flowsheet import Sheet

from chb.figlib import BACK, FULL, figure

H = 3.3


@figure("t1-01-good-and-bad-sheet", size=(FULL, H), kind="drawing",
        alt="Two flow sheets of one waterworks. In the upper one the middle box is called basin 2, an arrow with no number and no word leaves it and ends nowhere, and two arrows have the number 3. In the lower one the box is called settle, the arrow is number 4 and ends with the word mud, and each number stands only once.")
def way(c):
    page(c, FULL, H)
    c.segment((0.2, 4.2), (13.2, 4.2), color="muted", width=0.5, dash="dashed", layer=BACK)
    for y, name, bad in ((6.3, "badly", True), (2.1, "well", False)):
        words(c, 0.1, y + 1.6, name, pos="right", colour="mutedtext")
        s = Sheet(c)
        s.unit("mix", 3.4, y, "mix", w=1.6)
        s.unit("settle", 6.9, y, "basin 2" if bad else "settle", w=1.6)
        s.unit("filter", 10.4, y, "filter", w=1.6)
        s.go(1, (1.0, y), "mix", "river water", where=(0.1, y + 0.6, "right"))
        s.go(2, (3.4, y + 1.6), "mix", "salt solution", into="top", where=(3.7, y + 1.45, "right"))
        s.go(3, "mix", "settle", "cloudy water", where=(5.15, y + 0.68, "center"))
        if bad:
            s.go(None, "settle", (6.9, y - 1.3), out="bottom")
        else:
            s.go(4, "settle", (6.9, y - 1.5), "mud", out="bottom", kind="gone", where=(7.2, y - 1.35, "right"))
        s.go(3 if bad else 5, "settle", "filter", "settled water", where=(8.65, y + 0.68, "center"))
        s.go(6, "filter", (10.4, y - 1.5), "flakes", out="bottom", kind="gone", where=(10.7, y - 1.35, "right"))
        s.go(7, "filter", (12.9, y), "clear water", where=(13.35, y + 0.6, "left"))
