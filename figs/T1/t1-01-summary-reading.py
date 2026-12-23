"""T1, Chapter 1, the summary. One plant, read in four rounds."""

from _t1 import GREY, LINE, MARK, arrow, page, tint, words
from _t1_flowsheet import Sheet

from chb.figlib import FULL, figure

H = 3.3
PALE = "#C3C7CE"


@figure("t1-01-summary-reading", size=(FULL, H), kind="drawing",
        alt="The same plant of three boxes four times, each time with one thing in strong colour. 1, the ends: the arrows that come from outside and go outside. 2, the main road: the thick way from the left through all three boxes to the right. 3, what goes round again: the violet arrow over the top. 4, the line for your question: a dotted orange line round the second and the third box, with a ring at each arrow that it cuts.")
def way(c):
    page(c, FULL, H)
    names = ("1  first the ends", "2  then the main road", "3  then what goes round again", "4  last your own line")
    for k, name in enumerate(names):
        x0, y = 0.15 + 6.85 * (k % 2), 5.95 - 4.2 * (k // 2)
        words(c, x0, y + 2.1, name, pos="right")
        s = Sheet(c)
        xs = [x0 + 1.55, x0 + 3.2, x0 + 4.85]
        for i, x in enumerate(xs):
            s.unit(str(i), x, y, "", w=0.85, h=0.7, colour=GREY if k in (1, 3) else PALE)
        ends = [([(x0, y), (xs[0] - 0.425, y)], "mass"), ([(xs[2] + 0.425, y), (x0 + 6.3, y)], "mass"),
                ([(xs[1], y - 1.3), (xs[1], y - 0.35)], "mass"), ([(xs[2], y - 0.35), (xs[2], y - 1.3)], "gone")]
        inner = [([(xs[0] + 0.425, y), (xs[1] - 0.425, y)], "mass"), ([(xs[1] + 0.425, y), (xs[2] - 0.425, y)], "mass")]
        ring = [(xs[2], y + 0.35), (xs[2], y + 1.15), (xs[0], y + 1.15), (xs[0], y + 0.35)]
        for i, (pts, kind) in enumerate(ends):
            strong = k == 0 or (k == 1 and i < 2)
            arrow(c, pts, kind, colour=None if strong or k == 3 else PALE, width=2.6 if strong else 1.1)
        for pts, kind in inner:
            arrow(c, pts, kind, colour=None if k in (1, 3) else PALE, width=2.6 if k == 1 else 1.1)
        arrow(c, ring, "round", colour=None if k in (2, 3) else PALE, width=2.6 if k == 2 else 1.1)
        if k == 3:
            line = s.around("1", "2", pad=0.42, left=0.38)
            for p in ((line[0], y), (line[2], y), (xs[1], line[1]), (xs[2], line[1]), (xs[2], line[3])):
                c.circle(p, 0.1, color=LINE, width=1.3, fill="white", layer=MARK)
    c.segment((6.73, 0.2), (6.73, 8.2), color=tint(GREY, 0.5), width=0.5)
    c.segment((0.1, 4.15), (13.36, 4.15), color=tint(GREY, 0.5), width=0.5)
