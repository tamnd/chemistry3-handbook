"""T1, Chapter 3, Section 1. A purse with its line, and the box in which the picture ends."""

from _t1 import SUGAR, WATER, arrow, dotted_box, page, tint, words
from _t1_03 import DRY

from chb.figlib import FULL, figure

H = 2.5
assert 20 + 15 - 12 == 23


@figure("t1-03-purse", size=(FULL, H), kind="drawing",
        alt="Left: a purse with a dotted line round it. 15 come in from the left, 12 go out on the right, and in the purse 20 become 23. Right: a box with a dotted line in which round blue things turn into square red ones, although nothing crosses the line. The words say: here the picture of the purse ends.")
def way(c):
    page(c, FULL, H)
    x, y = 2.55, 2.3
    c.path([(x - 0.2, y + 0.2), (x + 0.1, y - 0.15), (x + 2.5, y - 0.15), (x + 2.8, y + 0.2), (x + 2.5, y + 1.75), (x + 0.1, y + 1.75)], closed=True, width=1.3, fill=tint(DRY, 0.6))
    c.path([(x + 0.05, y + 1.75), (x + 0.15, y + 2.05), (x + 2.45, y + 2.05), (x + 2.55, y + 1.75)], closed=True, width=1.3, fill=tint("#9AA3AF", 0.4))
    c.circle((x + 1.18, y + 2.2), 0.12, width=1.0, fill="white")
    c.circle((x + 1.42, y + 2.2), 0.12, width=1.0, fill="white")
    words(c, x + 1.3, y + 0.85, "20, then 23")
    dotted_box(c, 1.75, 1.75, 5.95, 5.0)
    for k, (dx, dy) in enumerate(((0, 0), (0.35, 0.22), (-0.05, 0.42))):
        c.circle((0.55 + dx, 3.9 + dy), 0.2, color=DRY, width=1.0, fill="#FDE68A")
        c.circle((7.0 + dx, 3.9 + dy), 0.2, color=DRY, width=1.0, fill="#FDE68A")
    arrow(c, [(0.4, 3.1), (2.3, 3.1)], "mass")
    arrow(c, [(5.4, 3.1), (7.3, 3.1)], "mass")
    words(c, 0.95, 2.6, "15 in")
    words(c, 6.75, 2.6, "12 out")
    words(c, 3.85, 1.15, "Coins only come and go.")
    dotted_box(c, 8.6, 1.75, 13.1, 5.0)
    c.path([(8.95, 2.1), (12.75, 2.1), (12.75, 4.65), (8.95, 4.65)], closed=True, width=1.1, fill="#F8F8F7", layer=0)
    for px, py in ((9.4, 4.1), (9.9, 3.5), (9.35, 2.9), (9.95, 2.55)):
        c.circle((px, py), 0.17, color=WATER, fill=tint(WATER, 0.5), width=0.9)
    c.arrow((10.4, 3.4), (11.2, 3.4), width=1.4)
    for px, py in ((11.7, 4.1), (12.3, 3.6), (11.65, 3.0), (12.25, 2.55)):
        c.path([(px - 0.16, py - 0.16), (px + 0.16, py - 0.16), (px + 0.16, py + 0.16), (px - 0.16, py + 0.16)], closed=True, color=SUGAR, fill=tint(SUGAR, 0.5), width=0.9)
    words(c, 10.85, 1.15, ["Here one kind is used up,", "and another one is made."], line=0.42)
    words(c, 3.85, 5.75, "a purse")
    words(c, 10.85, 5.75, "a box with a reaction")
