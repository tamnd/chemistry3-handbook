"""T1, Chapter 1. Two boxes with a large line and with a small one."""

from _t1 import page, words
from _t1_flowsheet import Sheet

from chb.figlib import FULL, figure

H = 2.15


@figure("t1-01-line-through-a-stream", size=(FULL, H), kind="drawing",
        alt="Twice the same two boxes, warm and settle, with five streams. On the left the dotted line goes round both boxes. Streams 1, 2, 4 and 5 cross it, and stream 3 lies inside. On the right the line goes round the box warm only, and streams 1, 2 and 3 cross it.")
def way(c):
    page(c, FULL, H)
    y = 2.95
    for x, large in ((0.0, True), (6.9, False)):
        s = Sheet(c)
        s.unit("warm", x + 1.9, y, "warm", w=1.15)
        s.unit("settle", x + 4.65, y, "settle", w=1.15)
        s.go(1, (x + 0.05, y), "warm", at=0.3)
        s.go(2, (x + 1.9, y + 2.2), "warm", into="top", at=0.25)
        s.go(3, "warm", "settle", at=0.5 if large else 0.6)
        s.go(4, "settle", (x + 4.65, y - 1.9), out="bottom", kind="gone", at=0.66)
        s.go(5, "settle", (x + 6.55, y), at=0.6)
        box = s.around(*(("warm", "settle") if large else ("warm",)), pad=0.42, left=0.3, right=0.3)
        ins, outs = s.crossing(box)
        assert (ins, outs) == (([1, 2], [4, 5]) if large else ([1, 2], [3]))
        words(c, x + 3.27, 0.4, "In: 1, 2. Out: 4, 5." if large else "In: 1, 2. Out: 3.")
    c.segment((6.73, 0.2), (6.73, 5.2), color="muted", width=0.5, dash="dashed")
