"""F7, Chapter 6, fig:chr-printed. The table of ammonia as a book prints it, with its five parts."""

from _f7 import INVERSION, MIRROR, RIGHT, SAME, TURN, page, table
from _f7_06 import square, tint

from chb.figlib import FULL, figure


@figure("f7-06-columns-of-a-printed-table", size=(FULL, 1.95), kind="drawing",
        alt="A printed table of C3v with coloured grounds for its parts, and a number in a ring for each. 1, upper left: the group. 2, the head: the classes with their sizes. 3, the left column: the names of the rows A1, A2 and E. 4, the middle: the numbers. 5, the two columns at the right: who lives there, with z, R z, the pairs x, y and R x, R y, and then the squares.")
def printed(c):
    page(c, FULL, 1.95)
    x, y, w, h, first = 0.5, 3.9, 1.3, 0.72, 1.4
    right, low = table(c, x, y, "C3v", w=w, h=h, first=first)
    middle = x + first + 3 * w
    assert right < 13.4, right
    parts = (((x, y - h), (x + first, y), SAME), ((x + first, y - h), (middle, y), TURN), ((x, low), (x + first, y - h), MIRROR),
             ((x + first, low), (middle, y - h), RIGHT), ((middle, low), (right, y - h), INVERSION))
    for p, q, color in parts:
        square(c, p, q, color=None, fill=tint(color, 0.86), layer=0)
    for p, k, words, color in (((x + first / 2, 4.4), 1, "group", SAME), ((x + first + 1.5 * w, 4.4), 2, "classes", TURN), ((x + first / 2, 0.5), 3, "rows", MIRROR),
                               ((x + first + 1.5 * w, 0.5), 4, "numbers", RIGHT), (((middle + right) / 2, 0.5), 5, "who lives there", INVERSION)):
        ring = (p[0] - 0.085 * len(words) - 0.12, p[1])
        c.circle(ring, 0.23, color=color, fill="white", width=1.1)
        c.text(ring, str(k), size="small", color=color)
        c.text((ring[0] + 0.36, p[1]), words, size="small", color=color, pos="right", gap=0)
