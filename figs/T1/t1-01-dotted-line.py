"""T1, Chapter 1. The line round two boxes, and the four arrows that cross it."""

from _t1 import LINE, MARK, page, tint, words
from _t1_flowsheet import Sheet

from chb.figlib import FULL, figure

H = 2.3


@figure("t1-01-dotted-line", size=(FULL, H), kind="drawing",
        alt="Two boxes, warm and settle, inside a dotted orange line. Cloudy juice, stream 1, and lime, stream 2, come in across the line. Mud, stream 4, and clear juice, stream 5, go out across it. Stream 3 runs from the first box to the second and does not reach the line. A small ring marks each of the four crossings.")
def way(c):
    page(c, FULL, H)
    s = Sheet(c)
    y = 2.95
    s.unit("warm", 5.0, y, "warm")
    s.unit("settle", 8.5, y, "settle")
    s.go(1, (1.4, y), "warm", "cloudy juice", at=0.28, where=(1.05, y + 0.55, "right"))
    s.go(2, (5.0, 5.3), "warm", "lime", into="top", at=0.25, where=(5.35, 5.1, "right"))
    s.go(3, "warm", "settle")
    s.go(4, "settle", (8.5, 0.5), "mud", out="bottom", kind="gone", at=0.72, where=(8.85, 0.6, "right"))
    s.go(5, "settle", (12.1, y), "clear juice", at=0.72, where=(12.95, y + 0.55, "left"))
    x0, y0, x1, y1 = s.around("warm", "settle", pad=0.75)
    assert s.crossing((x0, y0, x1, y1)) == ([1, 2], [4, 5])
    for p in ((x0, y), (5.0, y1), (8.5, y0), (x1, y)):
        c.circle(p, 0.13, color=LINE, width=1.4, fill="white", layer=MARK)
    words(c, x0 + 0.1, y0 - 0.35, "the line", pos="right", colour=LINE)
