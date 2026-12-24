"""T1, Chapter 3, Section 5. Two boxes in a row and the three lines that can be drawn."""

from _t1 import arrow, dotted_box, page, words
from _t1_03 import block
from _t1_flowsheet import diamond

from chb.figlib import FULL, figure

H = 2.35


@figure("t1-03-two-boxes-three-lines", size=(FULL, H), kind="drawing",
        alt="A box marked clean and a box marked boil down in a row. Stream 1 enters the first box, stream 2 leaves it downwards, stream 3 goes to the second box, stream 4 leaves that box upwards and stream 5 to the right. One dotted line goes round each box, and a third, wider one goes round both. The wide line cuts streams 1, 2, 4 and 5, but not stream 3.")
def way(c):
    page(c, FULL, H)
    y = 2.95
    block(c, 4.3, y, "clean")
    block(c, 9.1, y, "boil down", w=2.0)
    arrow(c, [(0.5, y), (3.45, y)])
    arrow(c, [(4.3, y - 0.6), (4.3, 0.2)])
    arrow(c, [(5.15, y), (8.1, y)])
    arrow(c, [(9.1, y + 0.6), (9.1, 5.75)], "gone")
    arrow(c, [(10.1, y), (13.0, y)])
    for n, x, v in ((1, 1.2, y), (2, 4.3, 0.75), (3, 6.6, y), (4, 9.1, 5.25), (5, 12.3, y)):
        diamond(c, x, v, n)
    dotted_box(c, 3.15, y - 0.95, 5.45, y + 0.95)
    dotted_box(c, 7.8, y - 0.95, 10.4, y + 0.95)
    dotted_box(c, 2.45, 1.25, 11.1, 4.65)
    words(c, 2.7, 4.25, "round both", pos="right", colour="mutedtext")
    words(c, 1.2, y + 0.55, "juice")
    words(c, 12.3, y + 0.55, "syrup")
    words(c, 9.5, 5.4, "steam", pos="right")
    words(c, 4.7, 0.65, "mud", pos="right")
