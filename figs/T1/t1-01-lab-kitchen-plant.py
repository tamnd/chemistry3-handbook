"""T1, Chapter 1, the lab. The sheet of a breakfast that has only begun."""

from _t1 import ENERGY, GREY, LINE, arrow, page, tint, words
from _t1_flowsheet import Sheet

from chb.figlib import FULL, figure

H = 3.2


@figure("t1-01-lab-kitchen-plant", size=(FULL, H), kind="drawing",
        alt="The beginning of the sheet of a breakfast. A dotted line stands for the kitchen. Two boxes have a verb: boil and cut. Three boxes are empty, with a dashed edge. Drawn so far are water from the tap into boil, electricity into boil, steam out, bread into cut, crumbs out to the bin, and slices from cut to an empty box. A list at the right names the doors: table, drain, bin, air.")
def way(c):
    page(c, FULL, H)
    s = Sheet(c)
    s.unit("boil", 3.9, 5.6, "boil", w=1.7)
    s.unit("cut", 3.9, 2.4, "cut", w=1.7)
    for x, y in ((7.3, 5.6), (7.3, 2.4), (10.0, 4.0)):
        c.path([(x - 0.85, y - 0.43), (x + 0.85, y - 0.43), (x + 0.85, y + 0.43), (x - 0.85, y + 0.43)], closed=True, color=GREY,
               width=0.9, dash="dashed", fill=tint(GREY, 0.96))
        words(c, x, y, "?", colour="mutedtext")
    s.go(1, (0.4, 5.6), "boil", "water", at=0.25, where=(0.1, 6.1, "right"))
    s.go(2, "boil", (3.9, 7.75), "steam", out="top", kind="gone", at=0.8, where=(4.25, 7.6, "right"))
    s.go(3, (0.4, 2.4), "cut", "bread", at=0.25, where=(0.1, 2.9, "right"))
    s.go(4, "cut", (3.9, 0.35), "crumbs", out="bottom", kind="gone", at=0.7, where=(4.25, 0.5, "right"))
    s.go(5, "cut", (6.42, 2.4), "slices", where=(5.6, 2.95, "center"))
    arrow(c, [(0.4, 4.6), (3.4, 4.6), (3.4, 5.17)], "energy")
    words(c, 0.1, 4.95, "electricity", pos="right", colour=ENERGY)
    c.rounded_rect(2.1, 1.15, 11.35, 6.85, 0.25, color=LINE, width=1.7, dash="dotted")
    words(c, 11.2, 7.15, "the kitchen", pos="left", colour=LINE)
    words(c, 11.7, 5.4, "Ways out:", pos="right")
    for k, t in enumerate(("table", "drain", "bin", "air")):
        words(c, 11.7, 4.9 - 0.45 * k, t, pos="right")
