"""T1, Chapter 3, data lab. The mill of Chapter 1. Stream 9 and stream 14 are covered. The table of the other streams stands in the text."""

from _t1 import LINE, arrow, page, tint, words
from _t1_mill import CANE, HEAT, MILL, SMOKE, WAYS, boxes, diamond

from chb.figlib import FULL, figure

H = 3.6
WAY = {5: "mass", 7: "gone", 9: "gone", 11: "gone", 13: "round", 14: "gone", 16: "gone"}
NUMBER = {1: (0.5, 5.5), 2: (3.0, 5.5), 3: (5.55, 5.5), 4: (6.85, 4.55), 5: (6.85, 6.8), 6: (8.1, 5.5), 7: (9.4, 4.55),
          8: (10.6, 5.5), 9: (12.35, 6.5), 10: (6.0, 3.4), 11: (2.3, 0.8), 12: (4.25, 1.7), 13: (4.45, 2.8), 14: (6.0, 0.8),
          15: (7.55, 1.7), 16: (9.35, 2.5), 17: (10.75, 1.7)}
NAME = {1: (0.1, 6.05, "right", "cane"), 4: (7.1, 4.2, "right", "water"), 5: (6.5, 6.8, "left", "wet fibre"), 7: (9.65, 4.2, "right", "mud"),
        8: (10.6, 6.25, "center", ["clear", "juice"]), 9: (12.35, 7.8, "center", "steam"), 10: (8.0, 3.68, "center", "syrup"), 11: (2.6, 0.5, "right", "steam"),
        14: (6.35, 0.35, "right", "molasses"), 16: (9.65, 2.75, "right", "steam"), 17: (11.75, 1.7, "right", "sugar")}
HIDDEN = {9: (12.9, 6.9), 14: (6.75, 0.85)}
assert MILL[9] == {"water": 65} and MILL[14] == {"water": 1, "sugar": 2, "other": 1} and sum(CANE.values()) == 100


@figure("t1-03-data-mill-in-a-day", size=(FULL, H), kind="drawing",
        alt="The flow sheet of the mill with nine boxes and the streams 1 to 17. Stream 9, the steam that leaves the box boil down, and stream 14, the molasses that leaves the box spin, have a question mark in a ring. All other streams have their numbers in the table of the text.")
def way(c):
    page(c, FULL, H)
    boxes(c)
    for n, pts in WAYS.items():
        arrow(c, pts, WAY.get(n, "mass"), width=2.2 if n in HIDDEN else 1.1)
        diamond(c, *NUMBER[n], n, r=0.23)
    arrow(c, SMOKE, "gone")
    arrow(c, HEAT, "energy")
    for x, y, pos, t in NAME.values():
        words(c, x, y, t, pos=pos)
    for x, y in HIDDEN.values():
        c.circle((x, y), 0.27, fill=tint(LINE, 0.8), width=1.1)
        words(c, x, y, "?")
