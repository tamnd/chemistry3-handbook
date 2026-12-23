"""S2, Back matter, fig:s2-numbers. Four numbers of the book in pictures."""

from _s2 import box, four, spoon
from _s2_00 import INK, WATER, WATER_EDGE, Art, small
from _s2_04 import cup
from _s2_11 import way

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-99-numbers", size=(FULL, 3.4), kind="drawing",
        alt="Four pictures. One: a cup with water up to a line, an arrow, and the same cup with ice that stands over the line. Two: an iceberg with "
            "a small part over the water. Three: an apple beside ten boxes, and more than eight of them are blue. Four: forty small spoons in four "
            "rows, and one of them is blue.")
def numbers(c):
    bs = four(c, 3.4)
    a = Art(c)
    x, y = bs[0][0], bs[0][1]
    cup(Art(c, (x + 2.35, y + 0.7), 1.25), 1.3, False, 1.3)
    way(c, [(x + 3.35, y + 1.75), (x + 4.1, y + 1.75)], head=0.2)
    cup(Art(c, (x + 5.1, y + 0.7), 1.25), 1.43, True, 1.3)
    b = bs[1]
    small(c, (b[0] + 1.2, b[1] + 0.2, b[2] - 0.5, b[3] - 0.2), "iceberg")
    b = bs[2]
    small(c, (b[0] + 0.9, b[1] + 0.5, b[0] + 3.1, b[3] - 0.7), "apple")
    for k in range(10):
        u, v = b[0] + 3.5 + 0.56 * (k % 5), b[1] + 2.0 - 0.6 * (k // 5)
        a.shape(box(u, v, u + 0.46, v + 0.46, 0.04), "#FFFFFF", None)
        full = 1.0 if k < 8 else 0.5 if k == 8 else 0.0
        if full:
            a.shape(box(u, v, u + 0.46 * full, v + 0.46, 0.02), "#8CC8E8", None)
        a.shape(box(u, v, u + 0.46, v + 0.46, 0.04), "none", INK, 1.2)
    b = bs[3]
    for k in range(40):
        u, v = b[0] + 1.15 + 0.52 * (k % 10), b[1] + 3.15 - 0.78 * (k // 10)
        col, line = ("#4A9FD0", "#1F557D") if k == 27 else ("#E3E7EC", "#6E7885")
        a.stroke([(u, v - 0.12), (u, v - 0.52)], line, 2.2, soft=False)
        a.dot((u, v), 0.15, col, line, 1.2)
