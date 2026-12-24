"""T1, Chapter 1. A plant that takes the salt out of sea water, with a line round two of its five boxes. The moving figure is
interactive/pla-line-to-move, with the same streams."""

from _t1 import page, words
from _t1_flowsheet import Sheet

from chb.figlib import FULL, figure

H = 2.75


@figure("t1-01-line-to-move", size=(FULL, H), kind="drawing",
        alt="Five boxes in a row: filter, push, part, mix, store. Stream 1 is sea water, 2 what the filter holds back, 3 clear sea water, 4 the same water under pressure, 5 salty water that leaves the box part, 6 fresh water, 7 minerals that enter the box mix, 8 drinking water, and 9 the water to the town. A dotted orange line stands round part and mix. Under the drawing: in, 4 and 7; out, 5 and 8.")
def way(c):
    page(c, FULL, H)
    s = Sheet(c)
    y = 4.0
    for k, name in enumerate(("filter", "push", "part", "mix", "store")):
        s.unit(name, 1.95 + 2.45 * k, y, name, w=1.3)
    s.go(1, (0.1, y), "filter", "sea water", where=(0.05, y + 0.65, "right"))
    s.go(2, "filter", (1.95, y - 1.75), ["what it", "holds back"], out="bottom", kind="gone", at=0.62, where=(2.2, y - 1.65, "right"))
    s.go(3, "filter", "push")
    s.go(4, "push", "part", at=0.35)
    s.go(5, "part", (6.85, y - 1.75), "salty water", out="bottom", kind="gone", at=0.72, where=(7.15, y - 1.6, "right"))
    s.go(6, "part", "mix", "fresh water", where=(8.07, y + 0.72, "center"))
    s.go(7, (9.3, y + 2.3), "mix", "minerals", into="top", at=0.2, where=(9.65, y + 2.1, "right"))
    s.go(8, "mix", "store", at=0.65)
    s.go(9, "store", (13.35, y), at=0.45, text="town", where=(13.4, y + 0.65, "left"))
    box = s.around("part", "mix", left=0.28, right=0.28, top=1.0, bottom=0.42)
    ins, outs = s.crossing(box)
    assert (ins, outs) == ([4, 7], [5, 8])
    words(c, 6.73, 1.05, f"Across the line go in: {ins[0]} and {ins[1]}.")
    words(c, 6.73, 0.55, f"Across the line go out: {outs[0]} and {outs[1]}.")
