"""T1, Chapter 3, problem. An invented lake with its rivers, the rain and the loss to the air."""

from _t1 import FILL, WATER, arrow, page, tint, words

from chb.figlib import FULL, figure

H = 2.7
DAY = (4.0 + 2.5 + 8e6 / 31.6e6 - 6.0 - 6e6 / 31.6e6) * 86400
assert 48000 < DAY < 49000


@figure("t1-03-problem-lake-with-two-rivers", size=(FULL, H), kind="drawing",
        alt="A lake in its bed, seen from the side. Two rivers come in from the left with 4.0 and 2.5 cubic metres in each second. A lower river leaves to the right with 6.0. Rain falls on the lake, 800 mm in the year, and water goes from the lake to the air, 600 mm in the year. The area of the lake is 10 square kilometres.")
def way(c):
    page(c, FULL, H)
    y = 3.1
    c.path([(3.6, y), (10.0, y), (9.3, 1.75), (7.6, 1.2), (5.2, 1.3), (4.1, 1.9)], closed=True, color=None, fill=tint(WATER, 0.6), layer=FILL)
    c.segment((3.6, y), (10.0, y), color=WATER, width=1.5)
    c.path([(2.9, 3.6), (3.6, y), (4.1, 1.9), (5.2, 1.3), (7.6, 1.2), (9.3, 1.75), (10.0, y), (10.5, 3.3)], width=1.5)
    arrow(c, [(0.4, 4.6), (3.5, 3.65)], colour=WATER, width=2.6)
    arrow(c, [(0.4, 2.0), (3.6, 2.6)], colour=WATER, width=2.0)
    arrow(c, [(9.95, 2.8), (13.1, 2.2)], colour=WATER, width=3.0)
    words(c, 0.3, 5.0, ["4.0 m³ in", "each second"], pos="right")
    words(c, 0.3, 1.2, ["2.5 m³ in", "each second"], pos="right")
    words(c, 11.9, 3.3, ["6.0 m³ in", "each second"])
    for x in (4.7, 5.2, 5.7):
        arrow(c, [(x, 5.2), (x, y + 0.15)], colour=WATER, width=1.1)
    for x in (7.9, 8.4, 8.9):
        arrow(c, [(x, y + 0.1), (x, 5.0)], "gone")
    words(c, 5.0, 6.0, ["rain: 800 mm", "in the year"])
    words(c, 8.8, 6.0, ["to the air: 600 mm", "in the year"])
    words(c, 6.8, 2.2, "area 10 km²")
